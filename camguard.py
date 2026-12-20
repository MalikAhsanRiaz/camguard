"""CamGuard Lab - defensive detector for camera-permission phishing pages.
Educational only: it scores a URL / page text for red flags. It never
requests a camera, captures media, or sends anything anywhere.
"""
import re
from urllib.parse import urlparse

LURE_WORDS = ["free followers", "free recharge", "win iphone", "verify age",
              "allow camera", "camera permission", "click allow", "join live",
              "video call gift", "unlock video"]
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "rb.gy", "cutt.ly"}
TRUSTED = {"youtube.com", "google.com", "instagram.com", "facebook.com",
           "zoom.us", "meet.google.com", "microsoft.com"}

def _is_trusted(host: str) -> bool:
    return host in TRUSTED or host.endswith(tuple("." + t for t in TRUSTED))


def score_url(url: str, page_text: str = "") -> dict:
    findings, score = [], 0
    p = urlparse(url if "://" in url else "https://" + url)
    host = (p.hostname or "").lower()
    text = (page_text or "").lower()
    if p.scheme != "https":
        score += 25; findings.append("HTTPS nahi hai (connection secure nahi)")
    if host in SHORTENERS:
        score += 25; findings.append("Shortened link hai - asal website chhupi hui hai")
    if re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", host or ""):
        score += 30; findings.append("Domain ki jagah IP address hai")
    if host.count(".") >= 3 and not _is_trusted(host):
        score += 15; findings.append("Bohat zyada subdomains - trusted naam ki nakal lagti hai")
    if any(b in host for b in ["youtube", "instagram", "facebook", "whatsapp", "zoom"]) and not _is_trusted(host):
        score += 35; findings.append("Mashhoor brand ka naam hai lekin domain asal nahi")
    hits = [w for w in LURE_WORDS if w in text]
    if hits:
        score += min(40, 15 * len(hits))
        findings.append("Lalach / camera-Allow wali language: " + ", ".join(hits))
    if "camera" in text and not _is_trusted(host):
        score += 20; findings.append("Ghair-mashhoor site camera mang rahi hai")
    score = min(100, score)
    verdict = "BLOCK" if score >= 60 else "REVIEW" if score >= 30 else "ALLOW"
    return {"score": score, "verdict": verdict, "findings": findings}

def check(url: str, page_text: str = "") -> dict:
    """Score one URL and print a human-readable verdict."""
    r = score_url(url, page_text)
    print(f"{r['score']:3}/100 {r['verdict']:6} {url}")
    for f in r["findings"]:
        print("   -", f)
    if not r["findings"]:
        print("   - Koi red flag nahi mila (phir bhi hamesha domain parho)")
    return r


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        # Usage: python camguard.py <url> [page text...]
        check(sys.argv[1], " ".join(sys.argv[2:]))
        raise SystemExit(0)
    demos = [
        ("https://youtube.com/watch?v=abc", "watch video"),
        ("http://bit.ly/free", "Win iPhone! Click Allow, allow camera to join live"),
        ("https://youtube-free-gift.example.xyz", "free followers - verify age, camera permission"),
    ]
    for u, t in demos:
        r = score_url(u, t)
        print(f"{r['score']:3}/100 {r['verdict']:6} {u}")
        for f in r["findings"]:
            print("   -", f)
