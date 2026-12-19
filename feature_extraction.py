import re
import ipaddress
from urllib.parse import urlparse

FEATURE_NAMES = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "NoOfSubDomain",
    "NoOfDigitsInURL",
    "NoOfLettersInURL",
    "NoOfSpecialChars",
    "NoOfDots",
    "NoOfHyphens",
    "NoOfAtSymbols",
    "NoOfUnderscores",
    "NoOfPercent",
    "NoOfQuestionMarks",
    "NoOfEquals",
    "NoOfSlashes",
    "HasHTTPS",
    "HasSuspiciousWords"
]


def extract_features(url):

    if not isinstance(url, str) or not url.strip():
        raise ValueError("Please enter a valid URL.")

    url = url.strip()

    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "http://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""

    if not domain:
        raise ValueError("Invalid URL or missing domain.")

    try:
        ipaddress.ip_address(domain)
        is_ip = 1
    except ValueError:
        is_ip = 0

    parts = domain.split(".")
    subdomains = max(len(parts) - 2, 0)

    suspicious_words = [
        "login",
        "verify",
        "update",
        "secure",
        "account",
        "banking",
        "password",
        "confirm",
        "signin",
        "wallet"
    ]

    url_lower = url.lower()
    suspicious = any(word in url_lower for word in suspicious_words)

    features = {
        "URLLength": len(url),
        "DomainLength": len(domain),
        "IsDomainIP": is_ip,
        "NoOfSubDomain": subdomains,
        "NoOfDigitsInURL": sum(c.isdigit() for c in url),
        "NoOfLettersInURL": sum(c.isalpha() for c in url),
        "NoOfSpecialChars": sum(not c.isalnum() for c in url),
        "NoOfDots": url.count("."),
        "NoOfHyphens": url.count("-"),
        "NoOfAtSymbols": url.count("@"),
        "NoOfUnderscores": url.count("_"),
        "NoOfPercent": url.count("%"),
        "NoOfQuestionMarks": url.count("?"),
        "NoOfEquals": url.count("="),
        "NoOfSlashes": url.count("/"),
        "HasHTTPS": 1 if parsed.scheme == "https" else 0,
        "HasSuspiciousWords": int(suspicious)
    }

    return [features[name] for name in FEATURE_NAMES]