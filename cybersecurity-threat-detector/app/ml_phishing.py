import re
from urllib.parse import urlparse

SUSPICIOUS_TLDS = {".zip",".xyz",".country",".click",".work",".gq",".ml",".ga",".cf"}

def phishing_score(url: str) -> float:
    try:
        u = urlparse(url)
        host = u.hostname or ""
        tld = "." + host.split(".")[-1] if "." in host else ""
        score = 0.0
        if re.match(r"^\d+\.\d+\.\d+\.\d+$", host): score += 0.6   # raw IP host
        if host.count(".") >= 3: score += 0.3                             # deep subdomains
        if tld.lower() in SUSPICIOUS_TLDS: score += 0.3                   # odd TLDs
        if len(url) > 90: score += 0.2                                    # very long URL
        if any(s in url for s in ["@","//@",":-","%00"]): score += 0.2    # weird chars
        return min(1.0, score)
    except Exception:
        return 0.5
