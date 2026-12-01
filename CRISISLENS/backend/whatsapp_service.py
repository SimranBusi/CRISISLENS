import re
from datetime import datetime

from database import create_citizen_report, get_connection

INCIDENT_PATTERNS = {
    "Fire": ["fire", "flames", "burning", "smoke", "blaze"],
    "Flood": ["flood", "flooding", "waterlogging", "water logged", "water entered"],
    "Accident": ["accident", "crash", "collision", "vehicle overturned"],
    "Landslide": ["landslide", "mudslide", "rocks fell", "road blocked by rocks"],
    "Earthquake": ["earthquake", "tremor", "shaking", "quake"],
    "Explosion": ["explosion", "blast", "exploded"],
    "Building Collapse": ["building collapsed", "collapse", "structure collapsed"],
    "Medical Emergency": ["medical emergency", "unconscious", "ambulance needed", "heart attack"],
}

LOCATION_PATTERNS = [
    r"\b(?:near|at|in|outside|opposite|behind|beside)\s+([A-Za-z0-9 .,'/-]{3,80}?)(?:[.!?,]|$)",
    r"\b(Andheri(?: East| West)?|Bandra(?: East| West)?|Dadar(?: East| West)?|Powai|Kurla|Borivali(?: East| West)?|Kandivali(?: East| West)?|Goregaon(?: East| West)?|Thane|Navi Mumbai|Mumbai|Pune|Delhi|Bengaluru|Bangalore|Hyderabad|Chennai|Kolkata)\b",
]


def _normalise(text):
    return re.sub(r"\s+", " ", text.strip())


def extract_incident_type(message):
    text = message.lower()
    scores = {}
    for incident_type, keywords in INCIDENT_PATTERNS.items():
        scores[incident_type] = sum(1 for word in keywords if word in text)
    best = max(scores, key=scores.get)
    return best if scores[best] else "Unknown"


def extract_location(message):
    clean = _normalise(message)
    for pattern in LOCATION_PATTERNS:
        match = re.search(pattern, clean, flags=re.IGNORECASE)
        if match:
            location = _normalise(match.group(1) if match.lastindex else match.group(0))
            location = re.sub(r"^(near|at|in|outside|opposite|behind|beside)\s+", "", location, flags=re.IGNORECASE)
            return location.strip(" .,-")
    return "Unknown"


def process_citizen_message(message, reporter_reference=""):
    message = _normalise(message)
    if not message:
        return {"status": "error", "message": "Empty citizen message."}

    incident_type = extract_incident_type(message)
    location = extract_location(message)

    report_id = create_citizen_report(
        complaint_text=message,
        location=location,
        incident_type=incident_type,
        reporter_reference=reporter_reference,
        channel="WHATSAPP"
    )

    return {
        "status": "success",
        "report_id": report_id,
        "channel": "WHATSAPP",
        "incident_type": incident_type,
        "location": location,
        "complaint_text": message,
        "report_status": "PENDING",
        "verification_status": "UNVERIFIED",
        "received_at": datetime.now().isoformat(),
        "message": "Citizen report received and queued for corroboration."
    }


def create_whatsapp_response(result):
    if result.get("status") != "success":
        return "CrisisLens could not process this report. Please provide the incident and location clearly."

    report_id = result.get("report_id")
    incident_type = result.get("incident_type") or "Unknown"
    location = result.get("location") or "Unknown"

    return (
        "CrisisLens Citizen Safety Desk\n\n"
        f"Report received: CL-R{int(report_id):04d}\n"
        f"Incident: {incident_type}\n"
        f"Location: {location}\n\n"
        "Status: PENDING\n"
        "Verification: UNVERIFIED\n\n"
        "Your report has been stored for corroboration against public intelligence. "
        "This does not confirm the incident yet."
    )
