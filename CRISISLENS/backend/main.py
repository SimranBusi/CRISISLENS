from fastapi import FastAPI, Query

from fastapi.middleware.cors import CORSMiddleware

from datetime import datetime
import hashlib

from whatsapp_service import (

    process_citizen_message,

    create_whatsapp_response,

)



from corroboration_service import (

    find_corroborating_incidents,

)



from osint_engine import collect_osint

from analyzer import analyze_article

from cti_engine import analyze_url
from blockchain_ledger import append_event, get_ledger, verify_chain



from database import (

    get_connection,

    create_incident,

    create_source,

    create_evidence,

    create_cti_report,

    update_citizen_report,

    get_evidence_graph,

)





# ============================================================

# CRISISLENS API

# ============================================================



app = FastAPI(

    title="CrisisLens OSINT API",

    description="Open Source Intelligence, Public Safety and Cyber Threat Intelligence Platform",

    version="1.0"

)





# ============================================================

# CORS

# ============================================================



app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],

)





# ============================================================

# HOME

# ============================================================



@app.get("/")

def home():



    return {

        "platform": "CrisisLens",

        "status": "Operational",

        "message": "OSINT Intelligence Engine Online"

    }





# ============================================================

# SYSTEM STATUS

# ============================================================



@app.get("/api/status")

def status():



    connection = get_connection()



    try:



        incident_count = connection.execute(

            "SELECT COUNT(*) AS count FROM incidents"

        ).fetchone()["count"]



        source_count = connection.execute(

            "SELECT COUNT(*) AS count FROM sources"

        ).fetchone()["count"]



        evidence_count = connection.execute(

            "SELECT COUNT(*) AS count FROM evidence"

        ).fetchone()["count"]



        citizen_report_count = connection.execute(

            "SELECT COUNT(*) AS count FROM citizen_reports"

        ).fetchone()["count"]



        cti_count = connection.execute(

            "SELECT COUNT(*) AS count FROM cti_reports"

        ).fetchone()["count"]



    finally:



        connection.close()



    return {

        "sources_analyzed": source_count,

        "active_incidents": incident_count,

        "evidence_records": evidence_count,

        "citizen_reports": citizen_report_count,

        "cti_reports": cti_count

    }





# ============================================================

# CHECK IF SOURCE ALREADY EXISTS

# ============================================================



def find_existing_incident(source_url):



    if not source_url:

        return None



    connection = get_connection()



    try:



        row = connection.execute(

            """

            SELECT incident_id

            FROM sources

            WHERE source_url = ?

            LIMIT 1

            """,

            (source_url,)

        ).fetchone()



        if row:



            return row["incident_id"]



        return None



    finally:



        connection.close()





# ============================================================

# SAVE ANALYZED INCIDENT

# ============================================================



def persist_incident(article, result):



    source_url = result.get("url", "")



    # --------------------------------------------------------

    # Prevent duplicate records when the same article is

    # scanned again.

    # --------------------------------------------------------



    existing_id = find_existing_incident(source_url)



    if existing_id:



        return existing_id, False



    incident_type = (

        result.get("incident_type")

        or "General"

    )



    title = (

        result.get("title")

        or "Untitled Incident"

    )



    location = (

        result.get("location")

        or "Unknown"

    )



    severity = (

        result.get("severity")

        or "LOW"

    )



    confidence = int(

        result.get("confidence") or 0

    )



    fatalities = int(

        result.get("fatalities") or 0

    )



    injuries = int(

        result.get("injuries") or 0

    )



    evidence_items = result.get("evidence") or []



    description = (

        result.get("title")

        or ""

    )



    # --------------------------------------------------------

    # Create incident

    # --------------------------------------------------------



    incident_id = create_incident(

        incident_type=incident_type,

        title=title,

        location=location,

        severity=severity,

        confidence=confidence,

        fatalities=fatalities,

        injuries=injuries,

        status="UNVERIFIED",

        source_type="OSINT",

        description=description

    )



    # --------------------------------------------------------

    # Create source

    # --------------------------------------------------------



    source_id = create_source(

        incident_id=incident_id,

        source_name=(

            result.get("source")

            or article.get("source")

            or "Public Source"

        ),

        source_url=source_url,

        source_type="PUBLIC_OSINT",

        published_at=result.get("published", "")

    )



    # --------------------------------------------------------

    append_event("INCIDENT_DETECTED", "INCIDENT", incident_id, {"incident_type": incident_type, "title": title, "location": location, "severity": severity, "confidence": confidence, "source_type": "OSINT"})

    append_event("SOURCE_RECORDED", "SOURCE", source_id, {"incident_id": incident_id, "source_name": result.get("source") or article.get("source") or "Public Source", "source_url": source_url, "published_at": result.get("published", "")})

    # Create evidence records

    # --------------------------------------------------------



    for evidence_item in evidence_items:



        create_evidence(

            incident_id=incident_id,

            source_id=source_id,

            evidence_type="impact_indicator",

            evidence_text=str(evidence_item),

            evidence_value=str(evidence_item),

            confidence=confidence

        )



    # --------------------------------------------------------

    # Store numeric impact indicators as evidence

    # --------------------------------------------------------



    if fatalities > 0:



        create_evidence(

            incident_id=incident_id,

            source_id=source_id,

            evidence_type="fatalities",

            evidence_text="Fatalities reported",

            evidence_value=str(fatalities),

            confidence=confidence

        )



    if injuries > 0:



        create_evidence(

            incident_id=incident_id,

            source_id=source_id,

            evidence_type="injuries",

            evidence_text="Injuries reported",

            evidence_value=str(injuries),

            confidence=confidence

        )



    for evidence_item in evidence_items:
        append_event("EVIDENCE_RECORDED", "EVIDENCE", incident_id, {"incident_id": incident_id, "source_id": source_id, "evidence_type": "impact_indicator", "evidence_text": str(evidence_item), "confidence": confidence})
    if fatalities > 0:
        append_event("EVIDENCE_RECORDED", "EVIDENCE", incident_id, {"incident_id": incident_id, "source_id": source_id, "evidence_type": "fatalities", "value": fatalities, "confidence": confidence})
    if injuries > 0:
        append_event("EVIDENCE_RECORDED", "EVIDENCE", incident_id, {"incident_id": incident_id, "source_id": source_id, "evidence_type": "injuries", "value": injuries, "confidence": confidence})

    return incident_id, True





# ============================================================

# OSINT SCAN

# ============================================================



@app.get("/api/scan")

def scan_osint():



    articles = collect_osint()



    analyzed_incidents = []



    new_database_records = 0



    for article in articles:



        try:



            result = analyze_article(article)



            incident_id, created = persist_incident(

                article,

                result

            )



            result["database_id"] = incident_id



            result["database_status"] = (

                "created"

                if created

                else "already_exists"

            )



            analyzed_incidents.append(result)



            if created:



                new_database_records += 1



        except Exception as error:



            print(

                "Analysis / database error:",

                error

            )



    return {



        "status": "success",



        "sources_collected": len(articles),



        "incidents_detected": len(

            analyzed_incidents

        ),



        "new_database_records": (

            new_database_records

        ),



        "incidents": analyzed_incidents

    }





# ============================================================

# CYBER THREAT INTELLIGENCE

# ============================================================



@app.get("/api/cti")

def cyber_threat_intelligence(

    url: str = Query(

        ...,

        description="URL or domain to analyze"

    )

):



    result = analyze_url(url)



    # --------------------------------------------------------

    # Store successful CTI analysis

    # --------------------------------------------------------



    if result.get("status") == "success":



        try:



            target = result.get(

                "target",

                {}

            )



            risk = result.get(

                "risk",

                {}

            )



            indicators = result.get(

                "indicators",

                []

            )



            reasons = result.get(

                "reasons",

                []

            )



            report_id = create_cti_report(



                url=target.get(

                    "url",

                    url

                ),



                domain=target.get(

                    "domain",

                    ""

                ),



                risk_score=int(

                    risk.get(

                        "score",

                        0

                    )

                ),



                risk_level=risk.get(

                    "level",

                    "LOW"

                ),



                confidence=int(

                    risk.get(

                        "confidence",

                        0

                    )

                ),



                indicators=indicators,



                reasons=reasons

            )



            result["database_id"] = report_id

            append_event("CTI_ANALYSIS", "CTI_REPORT", report_id, {"domain": target.get("domain", ""), "risk_score": int(risk.get("score", 0)), "risk_level": risk.get("level", "LOW"), "confidence": int(risk.get("confidence", 0)), "indicator_count": len(indicators)})



        except Exception as error:



            print(

                "CTI database error:",

                error

            )



    return result





# ============================================================

# GET SINGLE INCIDENT

# ============================================================



@app.get("/api/incidents/{incident_id}")

def get_incident(incident_id: int):



    connection = get_connection()



    try:



        incident = connection.execute(

            """

            SELECT *

            FROM incidents

            WHERE id = ?

            """,

            (incident_id,)

        ).fetchone()



        if not incident:



            return {

                "status": "error",

                "message": "Incident not found"

            }



        sources = connection.execute(

            """

            SELECT *

            FROM sources

            WHERE incident_id = ?

            ORDER BY id DESC

            """,

            (incident_id,)

        ).fetchall()



        evidence = connection.execute(

            """

            SELECT *

            FROM evidence

            WHERE incident_id = ?

            ORDER BY id ASC

            """,

            (incident_id,)

        ).fetchall()



        return {



            "status": "success",



            "incident": dict(

                incident

            ),



            "sources": [

                dict(source)

                for source in sources

            ],



            "evidence": [

                dict(item)

                for item in evidence

            ]

        }



    finally:



        connection.close()





# ============================================================

# EVIDENCE GRAPH

# ============================================================



# ============================================================

# DATABASE SUMMARY

# ============================================================



@app.get("/api/database/summary")

def database_summary():



    connection = get_connection()



    try:



        tables = {}



        table_names = [

            "incidents",

            "sources",

            "evidence",

            "citizen_reports",

            "cti_reports"

        ]



        for table in table_names:



            row = connection.execute(

                f"""

                SELECT COUNT(*) AS count

                FROM {table}

                """

            ).fetchone()



            tables[table] = row["count"]



        return {

            "status": "success",

            "database": "crisislens.db",

            "records": tables,

            "checked_at": datetime.now().isoformat()

        }



    finally:



        connection.close()



# ============================================================

# WHATSAPP CITIZEN REPORT WEBHOOK

# ============================================================



@app.post("/api/whatsapp/message")
def whatsapp_message(payload: dict):
    message = str(payload.get("message", "")).strip()
    reporter = str(payload.get("from", "")).strip()
    if not message:
        return {"status": "error", "message": "Citizen message is required."}
    result = process_citizen_message(message=message, reporter_reference=reporter)
    if result.get("status") == "success":
        append_event("WHATSAPP_REPORT_RECEIVED", "CITIZEN_REPORT", result.get("report_id"), {
            "channel": "WHATSAPP", "incident_type": result.get("incident_type"), "location": result.get("location"),
            "report_status": result.get("report_status", "PENDING"), "verification_status": result.get("verification_status", "UNVERIFIED"),
            "message_sha256": hashlib.sha256(message.encode("utf-8")).hexdigest()
        })
    return {"status": result.get("status"), "response": create_whatsapp_response(result), "report": result}


# CITIZEN REPORTS

# ============================================================



@app.get("/api/citizen-reports")

def get_citizen_reports():

    connection = get_connection()



    try:

        reports = connection.execute(

            """

            SELECT *

            FROM citizen_reports

            ORDER BY id DESC

            """

        ).fetchall()



        return {

            "status": "success",

            "count": len(reports),

            "reports": [dict(report) for report in reports]

        }



    finally:

        connection.close()



# ============================================================

# CITIZEN REPORT CORROBORATION

# ============================================================



@app.get("/api/citizen-reports/{report_id}/corroborate")

def corroborate_citizen_report(report_id: int):



    result = find_corroborating_incidents(

        report_id

    )



    if result.get("status") != "success":

        return result



    matches = result.get(

        "matches",

        []

    )



    # --------------------------------------------------------

    # Strongest corroborating incident

    # --------------------------------------------------------



    if matches:



        best_match = matches[0]



        if best_match["score"] >= 70:



            update_citizen_report(

                report_id=report_id,

                incident_id=best_match[

                    "incident_id"

                ],

                report_status="ANALYZED",

                verification_status="CORROBORATED"

            )



        elif best_match["score"] >= 40:



            update_citizen_report(

                report_id=report_id,

                incident_id=best_match[

                    "incident_id"

                ],

                report_status="ANALYZED",

                verification_status="UNVERIFIED"

            )



    else:



        update_citizen_report(

            report_id=report_id,

            report_status="ANALYZED",

            verification_status="UNVERIFIED"

        )



    append_event("CORROBORATION_RUN", "CITIZEN_REPORT", report_id, {"matches_found": len(matches), "best_match_score": matches[0].get("score") if matches else None, "best_incident_id": matches[0].get("incident_id") if matches else None, "resulting_status": ("CORROBORATED" if matches and matches[0].get("score", 0) >= 70 else "UNVERIFIED")})

    return {

        "status": "success",

        "report_id": report_id,

        "matches_found": len(matches),

        "matches": matches,

        "message": (

            "Citizen report compared against "

            "stored OSINT intelligence."

        )

    }

@app.get("/api/incidents/{incident_id}/evidence-graph")

def incident_evidence_graph(incident_id: int):



    result = get_evidence_graph(incident_id)



    if result.get("status") != "success":

        return result



    return result

# ============================================================
# TAMPER-EVIDENT AUDIT LEDGER
# ============================================================

@app.get("/api/blockchain/ledger")
def blockchain_ledger():
    ledger = get_ledger()
    return {"status": "success", "network": ledger.get("network"), "version": ledger.get("version"), "block_count": len(ledger.get("chain", [])), "last_hash": ledger.get("last_hash"), "chain": ledger.get("chain", [])}

@app.get("/api/blockchain/verify")
def blockchain_verify():
    return {"status": "success", **verify_chain()}
