import re

from database import get_connection


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(text):
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ============================================================
# LOCATION GROUPS
# ============================================================

LOCATION_GROUPS = {
    "mumbai": [
        "mumbai",
        "andheri",
        "andheri east",
        "andheri west",
        "bandra",
        "borivali",
        "dadar",
        "kandivali",
        "thane",
        "navi mumbai",
    ],
    "pune": [
        "pune",
    ],
    "delhi": [
        "delhi",
        "new delhi",
    ],
    "bengaluru": [
        "bengaluru",
        "bangalore",
    ],
    "chennai": [
        "chennai",
    ],
    "hyderabad": [
        "hyderabad",
    ],
    "kolkata": [
        "kolkata",
    ],
}


# ============================================================
# LOCATION RELATION
# ============================================================

def get_location_relation(
    citizen_location,
    incident_location,
    incident_text=""
):
    """
    Returns one of:

    EXACT
    CITY
    NONE
    UNKNOWN
    """

    if not citizen_location or not incident_location:
        return "UNKNOWN"

    citizen = normalize_text(citizen_location)
    incident = normalize_text(incident_location)
    full_incident_text = normalize_text(incident_text)

    if citizen in ["", "unknown"]:
        return "UNKNOWN"

    if incident in ["", "unknown"]:
        return "UNKNOWN"

    # --------------------------------------------------------
    # Exact database location match
    # --------------------------------------------------------

    if citizen == incident:
        return "EXACT"

    # --------------------------------------------------------
    # Specific citizen location appears in OSINT text
    #
    # Example:
    # Citizen: Andheri East
    # Incident location: Mumbai
    # Title: Fire reported in Andheri East
    #
    # This is stronger than simply saying both are Mumbai.
    # --------------------------------------------------------

    if citizen in full_incident_text:
        return "EXACT"

    # --------------------------------------------------------
    # City-level relationship
    # --------------------------------------------------------

    for city, locations in LOCATION_GROUPS.items():

        citizen_belongs_to_city = any(
            location in citizen
            for location in locations
        )

        incident_belongs_to_city = any(
            location in incident
            for location in locations
        )

        if (
            citizen_belongs_to_city
            and incident_belongs_to_city
        ):
            return "CITY"

    return "NONE"


# ============================================================
# INCIDENT TYPE MATCHING
# ============================================================

def incident_type_match(
    citizen_type,
    incident_type
):
    if not citizen_type or not incident_type:
        return False

    citizen = normalize_text(
        citizen_type
    )

    incident = normalize_text(
        incident_type
    )

    if citizen in [
        "",
        "general",
        "unknown",
    ]:
        return False

    return citizen == incident


# ============================================================
# IMPORTANT INCIDENT KEYWORDS
# ============================================================

IMPORTANT_KEYWORDS = {
    "fire",
    "flood",
    "flooding",
    "accident",
    "crash",
    "collision",
    "landslide",
    "earthquake",
    "cyclone",
    "smoke",
    "trapped",
    "injured",
    "injury",
    "building",
    "road",
    "rescue",
    "damage",
    "explosion",
    "evacuation",
}


# ============================================================
# KEYWORD OVERLAP
# ============================================================

def calculate_keyword_overlap(
    complaint,
    incident_text
):
    complaint_words = set(
        normalize_text(complaint).split()
    )

    incident_words = set(
        normalize_text(incident_text).split()
    )

    complaint_signals = (
        complaint_words
        & IMPORTANT_KEYWORDS
    )

    incident_signals = (
        incident_words
        & IMPORTANT_KEYWORDS
    )

    if not complaint_signals:
        return 0

    overlap = (
        complaint_signals
        & incident_signals
    )

    return len(overlap)


# ============================================================
# CORROBORATION SCORE
# ============================================================

def calculate_corroboration_score(
    citizen_report,
    incident
):

    score = 0
    reasons = []

    citizen_type = citizen_report.get(
        "incident_type",
        ""
    )

    incident_type = incident.get(
        "incident_type",
        ""
    )

    citizen_location = citizen_report.get(
        "location",
        ""
    )

    incident_location = incident.get(
        "location",
        ""
    )

    complaint = citizen_report.get(
        "complaint_text",
        ""
    )

    incident_text = " ".join([
        incident.get("title", ""),
        incident.get("description", ""),
        incident.get("location", ""),
    ])

    # --------------------------------------------------------
    # INCIDENT TYPE
    # --------------------------------------------------------

    type_matches = incident_type_match(
        citizen_type,
        incident_type
    )

    if type_matches:
        score += 30

        reasons.append(
            "Incident type matches"
        )

    # --------------------------------------------------------
    # LOCATION
    # --------------------------------------------------------

    location_relation = get_location_relation(
        citizen_location,
        incident_location,
        incident_text
    )

    if location_relation == "EXACT":

        score += 40

        reasons.append(
            "Specific location is consistent"
        )

    elif location_relation == "CITY":

        score += 15

        reasons.append(
            "Only city-level location consistency"
        )

    # --------------------------------------------------------
    # KEYWORD OVERLAP
    # --------------------------------------------------------

    keyword_overlap = calculate_keyword_overlap(
        complaint,
        incident_text
    )

    if keyword_overlap >= 3:

        score += 20

        reasons.append(
            "Multiple incident indicators overlap"
        )

    elif keyword_overlap == 2:

        score += 15

        reasons.append(
            "Incident indicators overlap"
        )

    elif keyword_overlap == 1:

        score += 5

        reasons.append(
            "One incident indicator overlaps"
        )

    # --------------------------------------------------------
    # SCORE CAP FOR CITY-ONLY MATCH
    # --------------------------------------------------------
    #
    # A city match must NOT become a confirmed
    # corroboration simply because the incident
    # type and keywords are similar.
    #
    # Example:
    #
    # Citizen: Fire + Andheri East
    # OSINT:   Fire + Mumbai
    #
    # => POSSIBLE_MATCH
    #
    # --------------------------------------------------------

    if location_relation == "CITY":
        score = min(score, 65)

    # --------------------------------------------------------
    # FINAL STATUS
    # --------------------------------------------------------

    if (
        location_relation == "EXACT"
        and type_matches
        and score >= 70
    ):

        status = "CORROBORATED"

    elif score >= 40:

        status = "POSSIBLE_MATCH"

    else:

        status = "NO_MATCH"

    return {
        "score": score,
        "status": status,
        "location_relation": location_relation,
        "keyword_overlap": keyword_overlap,
        "reasons": reasons,
    }


# ============================================================
# FIND CORROBORATING INCIDENTS
# ============================================================

def find_corroborating_incidents(
    citizen_report_id
):

    connection = get_connection()

    try:

        # ----------------------------------------------------
        # GET CITIZEN REPORT
        # ----------------------------------------------------

        citizen_row = connection.execute(
            """
            SELECT *
            FROM citizen_reports
            WHERE id = ?
            """,
            (citizen_report_id,)
        ).fetchone()

        if not citizen_row:

            return {
                "status": "error",
                "message": "Citizen report not found."
            }

        citizen_report = dict(
            citizen_row
        )

        # ----------------------------------------------------
        # GET STORED OSINT INCIDENTS
        # ----------------------------------------------------

        incident_rows = connection.execute(
            """
            SELECT *
            FROM incidents
            ORDER BY id DESC
            """
        ).fetchall()

        matches = []

        for incident_row in incident_rows:

            incident = dict(
                incident_row
            )

            result = calculate_corroboration_score(
                citizen_report,
                incident
            )

            # Keep possible and strong matches.
            if result["score"] >= 40:

                matches.append({
                    "incident_id": incident["id"],
                    "incident_type": incident[
                        "incident_type"
                    ],
                    "title": incident[
                        "title"
                    ],
                    "location": incident[
                        "location"
                    ],
                    "severity": incident[
                        "severity"
                    ],
                    "confidence": incident[
                        "confidence"
                    ],
                    "score": result[
                        "score"
                    ],
                    "status": result[
                        "status"
                    ],
                    "location_relation": result[
                        "location_relation"
                    ],
                    "keyword_overlap": result[
                        "keyword_overlap"
                    ],
                    "reasons": result[
                        "reasons"
                    ],
                })

        # ----------------------------------------------------
        # SORT BY SCORE
        # ----------------------------------------------------

        matches.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return {
            "status": "success",
            "citizen_report": citizen_report,
            "matches_found": len(matches),
            "matches": matches,
        }

    finally:

        connection.close()