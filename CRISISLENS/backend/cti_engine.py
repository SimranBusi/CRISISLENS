import re
from urllib.parse import urlparse


# ============================================================
# CRISISLENS - CYBER THREAT INTELLIGENCE ENGINE
# ============================================================

SUSPICIOUS_KEYWORDS = [
    "login",
    "signin",
    "verify",
    "verification",
    "account",
    "secure",
    "update",
    "password",
    "credential",
    "wallet",
    "payment",
    "bank",
    "crypto",
    "claim",
    "reward",
    "prize",
    "free",
    "urgent",
    "suspended",
    "unlock",
]

SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "cutt.ly",
    "ow.ly",
    "shorturl.at",
    "rebrand.ly",
}

SUSPICIOUS_TLDS = {
    ".tk",
    ".ml",
    ".ga",
    ".cf",
    ".gq",
    ".top",
    ".xyz",
    ".click",
    ".buzz",
}


# ============================================================
# NORMALIZE URL
# ============================================================

def normalize_url(value):

    value = value.strip()

    if not value:
        return ""

    if not value.startswith(("http://", "https://")):
        value = "https://" + value

    return value


# ============================================================
# EXTRACT DOMAIN
# ============================================================

def extract_domain(url):

    try:

        parsed = urlparse(url)

        domain = parsed.netloc.lower()

        if "@" in domain:
            domain = domain.split("@")[-1]

        domain = domain.split(":")[0]

        return domain

    except Exception:

        return ""


# ============================================================
# IP ADDRESS DETECTION
# ============================================================

def is_ip_address(domain):

    pattern = r"^(?:\d{1,3}\.){3}\d{1,3}$"

    return bool(re.match(pattern, domain))


# ============================================================
# SUSPICIOUS KEYWORDS
# ============================================================

def detect_suspicious_keywords(url):

    url_lower = url.lower()

    found = []

    for keyword in SUSPICIOUS_KEYWORDS:

        if keyword in url_lower:
            found.append(keyword)

    return found


# ============================================================
# URL STRUCTURE ANALYSIS
# ============================================================

def detect_url_features(url):

    parsed = urlparse(url)

    features = []

    domain = extract_domain(url)

    if parsed.scheme == "http":

        features.append(
            "Unencrypted HTTP connection"
        )

    if domain and is_ip_address(domain):

        features.append(
            "URL uses an IP address instead of a domain"
        )

    if len(url) > 120:

        features.append(
            "Unusually long URL"
        )

    if domain:

        parts = domain.split(".")

        if len(parts) >= 5:

            features.append(
                "Multiple nested subdomains"
            )

    if "@" in url:

        features.append(
            "URL contains @ symbol"
        )

    if domain.count("-") >= 3:

        features.append(
            "Multiple hyphens in domain"
        )

    return features


# ============================================================
# SUSPICIOUS TLD
# ============================================================

def detect_tld(domain):

    domain_lower = domain.lower()

    for tld in SUSPICIOUS_TLDS:

        if domain_lower.endswith(tld):
            return tld

    return None


# ============================================================
# URL SHORTENER
# ============================================================

def detect_shortener(domain):

    return domain.lower() in SHORTENER_DOMAINS


# ============================================================
# RISK CALCULATION
# ============================================================

def calculate_risk(
    domain,
    keyword_indicators,
    url_features,
    suspicious_tld,
    is_shortener
):

    score = 0

    reasons = []

    # --------------------------------------------------------
    # Suspicious keywords
    # --------------------------------------------------------

    if len(keyword_indicators) >= 4:

        score += 35

        reasons.append(
            "Multiple phishing-related keywords detected"
        )

    elif len(keyword_indicators) >= 2:

        score += 25

        reasons.append(
            "Multiple suspicious keywords detected"
        )

    elif len(keyword_indicators) == 1:

        score += 10

        reasons.append(
            "Potentially suspicious keyword detected"
        )

    # --------------------------------------------------------
    # URL features
    # --------------------------------------------------------

    for feature in url_features:

        if "Unencrypted HTTP" in feature:

            score += 20

        elif "IP address" in feature:

            score += 25

        elif "long URL" in feature:

            score += 10

        elif "nested subdomains" in feature:

            score += 10

        elif "@ symbol" in feature:

            score += 20

        elif "hyphens" in feature:

            score += 5

        reasons.append(feature)

    # --------------------------------------------------------
    # Suspicious TLD
    # --------------------------------------------------------

    if suspicious_tld:

        score += 15

        reasons.append(
            f"Domain uses potentially high-risk TLD: {suspicious_tld}"
        )

    # --------------------------------------------------------
    # URL shortener
    # --------------------------------------------------------

    if is_shortener:

        score += 10

        reasons.append(
            "URL shortening service detected"
        )

    # --------------------------------------------------------
    # Long domain
    # --------------------------------------------------------

    if len(domain) > 35:

        score += 5

        reasons.append(
            "Unusually long domain name"
        )

    # --------------------------------------------------------
    # Limit score
    # --------------------------------------------------------

    score = min(score, 100)

    # --------------------------------------------------------
    # Risk level
    # --------------------------------------------------------

    if score >= 60:

        risk_level = "HIGH"

    elif score >= 30:

        risk_level = "MEDIUM"

    else:

        risk_level = "LOW"

    return score, risk_level, reasons


# ============================================================
# MAIN CTI ANALYSIS
# ============================================================

def analyze_url(input_value):

    url = normalize_url(input_value)

    if not url:

        return {
            "status": "error",
            "message": "URL or domain is required."
        }

    try:

        parsed = urlparse(url)

        if not parsed.netloc:

            return {
                "status": "error",
                "message": "Invalid URL or domain."
            }

        domain = extract_domain(url)

        if not domain:

            return {
                "status": "error",
                "message": "Unable to extract domain."
            }

        # ----------------------------------------------------
        # Extract indicators
        # ----------------------------------------------------

        keyword_indicators = detect_suspicious_keywords(url)

        url_features = detect_url_features(url)

        suspicious_tld = detect_tld(domain)

        is_shortener = detect_shortener(domain)

        ip_address = is_ip_address(domain)

        # ----------------------------------------------------
        # Calculate risk
        # ----------------------------------------------------

        risk_score, risk_level, reasons = calculate_risk(
            domain,
            keyword_indicators,
            url_features,
            suspicious_tld,
            is_shortener
        )

        # ----------------------------------------------------
        # Build indicators
        # ----------------------------------------------------

        indicators = []

        if keyword_indicators:

            indicators.append({
                "type": "Suspicious Keywords",
                "value": keyword_indicators
            })

        if url_features:

            indicators.append({
                "type": "URL Features",
                "value": url_features
            })

        if suspicious_tld:

            indicators.append({
                "type": "Suspicious TLD",
                "value": suspicious_tld
            })

        if is_shortener:

            indicators.append({
                "type": "URL Shortener",
                "value": domain
            })

        if ip_address:

            indicators.append({
                "type": "IP Address",
                "value": domain
            })

        # ----------------------------------------------------
        # Confidence
        # ----------------------------------------------------

        evidence_count = len(indicators)

        if evidence_count >= 3:

            confidence = 90

        elif evidence_count == 2:

            confidence = 80

        elif evidence_count == 1:

            confidence = 70

        else:

            confidence = 60

        # ----------------------------------------------------
        # Final result
        # ----------------------------------------------------

        return {
            "status": "success",

            "target": {
                "url": url,
                "domain": domain
            },

            "risk": {
                "score": risk_score,
                "level": risk_level,
                "confidence": confidence
            },

            "indicators": indicators,

            "analysis": {
                "suspicious_keywords": keyword_indicators,
                "url_features": url_features,
                "suspicious_tld": suspicious_tld,
                "is_url_shortener": is_shortener,
                "is_ip_address": ip_address
            },

            "reasons": reasons,

            "source": {
                "type": "Public URL / Domain Analysis",
                "verified": False
            },

            "disclaimer": (
                "This is a preliminary rule-based CTI assessment "
                "based on publicly observable URL and domain "
                "characteristics. A risk level does not by itself "
                "confirm that a domain is malicious."
            )
        }

    except Exception as error:

        return {
            "status": "error",
            "message": f"CTI analysis failed: {str(error)}"
        }