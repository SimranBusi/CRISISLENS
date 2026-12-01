import re


# ============================================================
# INCIDENT TYPES
# ============================================================

INCIDENT_KEYWORDS = {
    "Flood": [
        "flood",
        "flooding",
        "waterlogging",
        "inundation",
        "overflow",
    ],

    "Fire": [
        "fire",
        "blaze",
        "burning",
        "inferno",
    ],

    "Landslide": [
        "landslide",
        "mudslide",
        "rockslide",
    ],

    "Cyclone": [
        "cyclone",
        "storm",
        "tropical storm",
    ],

    "Earthquake": [
        "earthquake",
        "tremor",
        "quake",
    ],

    "Accident": [
        "accident",
        "collision",
        "crash",
        "road accident",
    ],

    "Cyber Crime": [
        "cyber crime",
        "cybercrime",
        "phishing",
        "scam",
        "fraud",
        "ransomware",
        "malware",
        "cyber attack",
    ],
}


# ============================================================
# LOCATIONS
# ============================================================

LOCATION_KEYWORDS = [
    "Mumbai",
    "Pune",
    "Delhi",
    "Bengaluru",
    "Bangalore",
    "Chennai",
    "Kolkata",
    "Hyderabad",
    "Ahmedabad",
    "Jaipur",
    "Lucknow",
    "Shimla",
    "Manali",
    "Chandigarh",
    "Gurgaon",
    "Gurugram",
    "Noida",

    "Himachal Pradesh",
    "Maharashtra",
    "Gujarat",
    "Rajasthan",
    "Kerala",
    "Tamil Nadu",
    "Uttar Pradesh",
    "Uttarakhand",
    "West Bengal",
    "Karnataka",
    "Madhya Pradesh",
    "Bihar",
    "Odisha",

    "India",
    "Nepal",
]


# ============================================================
# INCIDENT DETECTION
# ============================================================

def detect_incident(text):

    text_lower = text.lower()

    detected = []

    for incident_type, keywords in INCIDENT_KEYWORDS.items():

        for keyword in keywords:

            if keyword in text_lower:
                detected.append(incident_type)
                break

    if not detected:
        return "General"

    return detected[0]


# ============================================================
# LOCATION DETECTION
# ============================================================

def detect_location(text):

    text_lower = text.lower()

    for location in LOCATION_KEYWORDS:

        if location.lower() in text_lower:
            return location

    return "Unknown"


# ============================================================
# EVIDENCE SIGNAL DETECTION
# ============================================================

def detect_evidence(text):

    text_lower = text.lower()

    evidence = []

    # Fatalities
    if any(
        word in text_lower
        for word in [
            "death",
            "deaths",
            "dead",
            "killed",
            "fatal",
            "fatalities",
        ]
    ):
        evidence.append("Fatalities reported")

    # Injuries
    if any(
        word in text_lower
        for word in [
            "injured",
            "injury",
            "injuries",
            "hurt",
        ]
    ):
        evidence.append("Injuries reported")

    # Evacuation
    if any(
        word in text_lower
        for word in [
            "evacuated",
            "evacuation",
            "evacuate",
        ]
    ):
        evidence.append("Evacuation reported")

    # Infrastructure / property damage
    if any(
        word in text_lower
        for word in [
            "damage",
            "damaged",
            "destroyed",
            "houses damaged",
            "buildings damaged",
            "infrastructure damage",
        ]
    ):
        evidence.append("Infrastructure damage")

    # Emergency response
    if any(
        word in text_lower
        for word in [
            "rescue",
            "rescue operation",
            "emergency response",
            "emergency services",
            "relief operation",
        ]
    ):
        evidence.append("Emergency response")

    # Severe conditions
    if any(
        word in text_lower
        for word in [
            "severe",
            "critical",
            "major",
            "massive",
            "extreme",
        ]
    ):
        evidence.append("Severe conditions")

    return evidence


# ============================================================
# EXTRACT NUMERIC IMPACT
# ============================================================

def extract_impact_numbers(text):

    text_lower = text.lower()

    fatalities = 0
    injuries = 0

    # Examples:
    # 10 people killed
    # 5 deaths
    # 20 injured

    fatal_patterns = [
        r"(\d+)\s+(?:people\s+)?(?:killed|dead|deaths|fatalities)",
        r"(?:killed|dead|deaths|fatalities)\s*[:\-]?\s*(\d+)",
    ]

    injury_patterns = [
        r"(\d+)\s+(?:people\s+)?(?:injured|injuries)",
        r"(?:injured|injuries)\s*[:\-]?\s*(\d+)",
    ]

    for pattern in fatal_patterns:

        match = re.search(pattern, text_lower)

        if match:
            fatalities = int(match.group(1))
            break

    for pattern in injury_patterns:

        match = re.search(pattern, text_lower)

        if match:
            injuries = int(match.group(1))
            break

    return fatalities, injuries


# ============================================================
# SEVERITY CALCULATION
# ============================================================

def calculate_severity(text):

    text_lower = text.lower()

    evidence = detect_evidence(text)

    fatalities, injuries = extract_impact_numbers(text)

    score = 0

    # --------------------------------------------------------
    # Fatalities
    # --------------------------------------------------------

    if fatalities >= 10:
        score += 5

    elif fatalities >= 3:
        score += 4

    elif fatalities >= 1:
        score += 3

    elif "Fatalities reported" in evidence:
        score += 3

    # --------------------------------------------------------
    # Injuries
    # --------------------------------------------------------

    if injuries >= 20:
        score += 3

    elif injuries >= 5:
        score += 2

    elif injuries >= 1:
        score += 1

    elif "Injuries reported" in evidence:
        score += 1

    # --------------------------------------------------------
    # Evacuation
    # --------------------------------------------------------

    if "Evacuation reported" in evidence:
        score += 2

    # --------------------------------------------------------
    # Infrastructure damage
    # --------------------------------------------------------

    if "Infrastructure damage" in evidence:
        score += 2

    # --------------------------------------------------------
    # Emergency response
    # --------------------------------------------------------

    if "Emergency response" in evidence:
        score += 1

    # --------------------------------------------------------
    # Severe conditions
    # --------------------------------------------------------

    if "Severe conditions" in evidence:
        score += 2

    # --------------------------------------------------------
    # Keyword-based escalation
    # --------------------------------------------------------

    if any(
        word in text_lower
        for word in [
            "major disaster",
            "mass casualty",
            "large scale",
            "massive destruction",
        ]
    ):
        score += 3

    # ========================================================
    # FINAL SEVERITY
    # ========================================================

    if score >= 5:
        severity = "HIGH"

    elif score >= 2:
        severity = "MEDIUM"

    else:
        severity = "LOW"

    return severity, evidence, fatalities, injuries


# ============================================================
# CONFIDENCE
# ============================================================

def calculate_confidence(
    incident,
    location,
    evidence,
    source="",
):

    score = 40

    # Incident identified
    if incident != "General":
        score += 20

    # Location identified
    if location != "Unknown":
        score += 20

    # Evidence found
    if len(evidence) >= 1:
        score += 10

    # Source exists
    if source:
        score += 5

    return min(score, 95)


# ============================================================
# MAIN ARTICLE ANALYZER
# ============================================================

def analyze_article(article):

    title = article.get("title", "")
    summary = article.get("summary", "")
    source = article.get("source", "")

    text = title + " " + summary

    incident = detect_incident(text)

    location = detect_location(text)

    severity, evidence, fatalities, injuries = (
        calculate_severity(text)
    )

    confidence = calculate_confidence(
        incident,
        location,
        evidence,
        source,
    )

    return {

        "title": title,

        "source": source,

        "url": article.get("url", ""),

        "published": article.get("published", ""),

        "incident_type": incident,

        "location": location,

        "severity": severity,

        "confidence": confidence,

        "evidence": evidence,

        "fatalities": fatalities,

        "injuries": injuries,

        "severity_reason": (
            evidence
            if evidence
            else ["No major impact indicators detected"]
        ),
    }