import sqlite3
from pathlib import Path
from datetime import datetime


# ============================================================
# CRISISLENS DATABASE
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "crisislens.db"


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():
    connection = sqlite3.connect(
        DATABASE_PATH,
        check_same_thread=False
    )

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# ============================================================
# INITIALIZE DATABASE
# ============================================================

def init_database():

    connection = get_connection()

    cursor = connection.cursor()

    # --------------------------------------------------------
    # INCIDENTS
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            incident_type TEXT NOT NULL,

            title TEXT,

            location TEXT,

            severity TEXT,

            confidence INTEGER,

            fatalities INTEGER DEFAULT 0,

            injuries INTEGER DEFAULT 0,

            status TEXT DEFAULT 'UNVERIFIED',

            source_type TEXT,

            description TEXT,

            created_at TEXT NOT NULL,

            updated_at TEXT NOT NULL
        )
    """)

    # --------------------------------------------------------
    # SOURCES
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sources (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            incident_id INTEGER NOT NULL,

            source_name TEXT,

            source_url TEXT,

            source_type TEXT,

            published_at TEXT,

            collected_at TEXT NOT NULL,

            FOREIGN KEY (incident_id)
                REFERENCES incidents(id)
                ON DELETE CASCADE
        )
    """)

    # --------------------------------------------------------
    # EVIDENCE
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evidence (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            incident_id INTEGER NOT NULL,

            source_id INTEGER,

            evidence_type TEXT,

            evidence_text TEXT,

            evidence_value TEXT,

            confidence INTEGER,

            created_at TEXT NOT NULL,

            FOREIGN KEY (incident_id)
                REFERENCES incidents(id)
                ON DELETE CASCADE,

            FOREIGN KEY (source_id)
                REFERENCES sources(id)
                ON DELETE SET NULL
        )
    """)

    # --------------------------------------------------------
    # CITIZEN REPORTS
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citizen_reports (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            incident_id INTEGER,

            reporter_reference TEXT,

            channel TEXT DEFAULT 'WHATSAPP',

            complaint_text TEXT NOT NULL,

            location TEXT,

            incident_type TEXT,

            report_status TEXT DEFAULT 'PENDING',

            verification_status TEXT DEFAULT 'UNVERIFIED',

            created_at TEXT NOT NULL,

            updated_at TEXT NOT NULL,

            FOREIGN KEY (incident_id)
                REFERENCES incidents(id)
                ON DELETE SET NULL
        )
    """)

    # --------------------------------------------------------
    # CTI REPORTS
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cti_reports (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            url TEXT NOT NULL,

            domain TEXT,

            risk_score INTEGER,

            risk_level TEXT,

            confidence INTEGER,

            indicators TEXT,

            reasons TEXT,

            created_at TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()


# ============================================================
# INCIDENT CREATION
# ============================================================

def create_incident(
    incident_type,
    title="",
    location="Unknown",
    severity="LOW",
    confidence=0,
    fatalities=0,
    injuries=0,
    status="UNVERIFIED",
    source_type="OSINT",
    description=""
):

    connection = get_connection()

    cursor = connection.cursor()

    now = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO incidents (
            incident_type,
            title,
            location,
            severity,
            confidence,
            fatalities,
            injuries,
            status,
            source_type,
            description,
            created_at,
            updated_at
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        incident_type,
        title,
        location,
        severity,
        confidence,
        fatalities,
        injuries,
        status,
        source_type,
        description,
        now,
        now
    ))

    incident_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return incident_id


# ============================================================
# SOURCE CREATION
# ============================================================

def create_source(
    incident_id,
    source_name,
    source_url="",
    source_type="PUBLIC",
    published_at=""
):

    connection = get_connection()

    cursor = connection.cursor()

    now = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO sources (
            incident_id,
            source_name,
            source_url,
            source_type,
            published_at,
            collected_at
        )

        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        incident_id,
        source_name,
        source_url,
        source_type,
        published_at,
        now
    ))

    source_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return source_id


# ============================================================
# EVIDENCE CREATION
# ============================================================

def create_evidence(
    incident_id,
    evidence_type,
    evidence_text,
    evidence_value="",
    confidence=0,
    source_id=None
):

    connection = get_connection()

    cursor = connection.cursor()

    now = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO evidence (
            incident_id,
            source_id,
            evidence_type,
            evidence_text,
            evidence_value,
            confidence,
            created_at
        )

        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        incident_id,
        source_id,
        evidence_type,
        evidence_text,
        evidence_value,
        confidence,
        now
    ))

    evidence_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return evidence_id


# ============================================================
# CITIZEN REPORT CREATION
# ============================================================

def create_citizen_report(
    complaint_text,
    location="",
    incident_type="Unknown",
    reporter_reference="",
    channel="WHATSAPP"
):

    connection = get_connection()

    cursor = connection.cursor()

    now = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO citizen_reports (
            reporter_reference,
            channel,
            complaint_text,
            location,
            incident_type,
            report_status,
            verification_status,
            created_at,
            updated_at
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        reporter_reference,
        channel,
        complaint_text,
        location,
        incident_type,
        "PENDING",
        "UNVERIFIED",
        now,
        now
    ))

    report_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return report_id


# ============================================================
# CTI REPORT CREATION
# ============================================================

def create_cti_report(
    url,
    domain,
    risk_score,
    risk_level,
    confidence,
    indicators,
    reasons
):

    connection = get_connection()

    cursor = connection.cursor()

    now = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO cti_reports (
            url,
            domain,
            risk_score,
            risk_level,
            confidence,
            indicators,
            reasons,
            created_at
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        url,
        domain,
        risk_score,
        risk_level,
        confidence,
        str(indicators),
        str(reasons),
        now
    ))

    report_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return report_id


# ============================================================
# GET INCIDENT
# ============================================================

def get_incident(incident_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM incidents
        WHERE id = ?
    """, (incident_id,))

    incident = cursor.fetchone()

    connection.close()

    if incident:
        return dict(incident)

    return None


# ============================================================
# GET EVIDENCE GRAPH
# ============================================================
def get_evidence_graph(incident_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # ---------------------------------------------------------
        # 1. INCIDENT
        # ---------------------------------------------------------
        cursor.execute(
            """
            SELECT *
            FROM incidents
            WHERE id = ?
            """,
            (incident_id,)
        )

        incident_row = cursor.fetchone()

        if not incident_row:
            return {
                "status": "error",
                "message": "Incident not found."
            }

        incident = dict(incident_row)

        # ---------------------------------------------------------
        # 2. SOURCES
        # ---------------------------------------------------------
        cursor.execute(
            """
            SELECT *
            FROM sources
            WHERE incident_id = ?
            ORDER BY id ASC
            """,
            (incident_id,)
        )

        sources = [
            dict(source)
            for source in cursor.fetchall()
        ]

        # ---------------------------------------------------------
        # 3. EVIDENCE
        # ---------------------------------------------------------
        cursor.execute(
            """
            SELECT *
            FROM evidence
            WHERE incident_id = ?
            ORDER BY id ASC
            """,
            (incident_id,)
        )

        evidence = [
            dict(item)
            for item in cursor.fetchall()
        ]

        # ---------------------------------------------------------
        # 4. RELATED CITIZEN REPORTS
        #
        # These are actual reports stored in citizen_reports and
        # linked to this incident through incident_id.
        # ---------------------------------------------------------
        cursor.execute(
            """
            SELECT
                id,
                incident_id,
                reporter_reference,
                channel,
                complaint_text,
                location,
                incident_type,
                report_status,
                verification_status,
                created_at
            FROM citizen_reports
            WHERE incident_id = ?
            ORDER BY id DESC
            """,
            (incident_id,)
        )

        citizen_reports = [
            dict(report)
            for report in cursor.fetchall()
        ]

        # ---------------------------------------------------------
        # 5. RELATED OSINT INCIDENTS
        #
        # Same incident type + same location are considered
        # related intelligence, NOT automatically the same event.
        # ---------------------------------------------------------
        cursor.execute(
            """
            SELECT
                id,
                incident_type,
                title,
                location,
                severity,
                confidence,
                status,
                source_type,
                created_at
            FROM incidents
            WHERE id != ?
              AND incident_type = ?
              AND location = ?
            ORDER BY id DESC
            LIMIT 10
            """,
            (
                incident_id,
                incident.get("incident_type"),
                incident.get("location")
            )
        )

        related_incidents = [
            dict(item)
            for item in cursor.fetchall()
        ]

        # ---------------------------------------------------------
        # 6. COMBINE RELATED REPORTS
        # ---------------------------------------------------------
        related_reports = []

        for report in citizen_reports:

            related_reports.append({
                "type": "CITIZEN_REPORT",
                "id": report["id"],
                "incident_id": report["incident_id"],
                "title": "Citizen Report",
                "location": report.get("location"),
                "incident_type": report.get("incident_type"),
                "status": report.get("verification_status"),
                "report_status": report.get("report_status"),
                "description": report.get("complaint_text"),
                "created_at": report.get("created_at")
            })

        for related in related_incidents:

            related_reports.append({
                "type": "OSINT_INCIDENT",
                "id": related["id"],
                "incident_id": related["id"],
                "title": related.get("title"),
                "location": related.get("location"),
                "incident_type": related.get("incident_type"),
                "severity": related.get("severity"),
                "confidence": related.get("confidence"),
                "status": related.get("status"),
                "relationship": "SAME_TYPE_AND_LOCATION",
                "created_at": related.get("created_at")
            })

        # ---------------------------------------------------------
        # 7. GRAPH
        # ---------------------------------------------------------
        graph = {
            "incident": incident,

            "sources": sources,

            "evidence": evidence,

            "related_reports": related_reports,

            "summary": {
                "source_count": len(sources),
                "evidence_count": len(evidence),
                "related_report_count": len(related_reports)
            }
        }

        return {
            "status": "success",
            "incident_id": incident_id,
            "graph": graph
        }

    finally:
        connection.close()
# ============================================================
# INITIALIZE DATABASE WHEN MODULE LOADS
# ============================================================
def update_citizen_report(
    report_id,
    incident_id=None,
    report_status=None,
    verification_status=None
):
    connection = get_connection()

    try:
        fields = []
        values = []

        if incident_id is not None:
            fields.append("incident_id = ?")
            values.append(incident_id)

        if report_status is not None:
            fields.append("report_status = ?")
            values.append(report_status)

        if verification_status is not None:
            fields.append("verification_status = ?")
            values.append(verification_status)

        fields.append("updated_at = ?")
        values.append(datetime.now().isoformat())

        values.append(report_id)

        connection.execute(
            f"""
            UPDATE citizen_reports
            SET {", ".join(fields)}
            WHERE id = ?
            """,
            values
        )

        connection.commit()

    finally:
        connection.close()
