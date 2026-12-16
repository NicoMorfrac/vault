"""Pure reporting rules shared with MORFRAC's scheduled jobs."""
from datetime import date, timedelta
from math import isfinite


def periods(run_date, days):
    anchor = date.fromisoformat(run_date)
    def back(n):
        return (anchor - timedelta(days=n)).isoformat()
    return (back(days), back(1)), (back(2 * days), back(days + 1))


def count(value):
    n = float(value)
    if not isfinite(n) or not n.is_integer() or n < 0 or n > 10**12:
        raise ValueError("Invalid count")
    return int(n)


def audit(row):
    """Report transport failures separately. Heuristics apply only to indexable pages."""
    status = str(row["status_code"]).strip().lower()
    error = str(row["error"]).strip().lower()
    if status in ("", "none", "nan") or error not in ("", "none", "nan"):
        return ["Fetch failure"]
    code = count(status)
    if not 100 <= code <= 599:
        raise ValueError("Invalid status")
    if code >= 400:
        return [f"HTTP {code}"]
    flag = str(row["indexable"]).strip().lower()
    if flag in ("0", "false") or code != 200:
        return []
    if flag not in ("true", "1"):
        raise ValueError("Invalid indexability")
    issues = []
    title, meta, h1 = (count(row[k]) for k in ("title_length", "meta_description_length", "h1_count"))
    if title < 30:
        issues.append("Short title" if title else "Missing title")
    elif title > 65:
        issues.append("Long title")
    if meta < 80:
        issues.append("Short meta description" if meta else "Missing meta description")
    elif meta > 170:
        issues.append("Long meta description")
    if h1 != 1:
        issues.append("Multiple H1" if h1 else "Missing H1")
    if count(row["images_missing_alt"]):
        issues.append("Images missing alt text")
    if count(row["word_count"]) < 300:
        issues.append("Thin content")
    if count(row["internal_link_count"]) < 3:
        issues.append("Weak internal linking")
    return issues


def enrich(frame):
    if frame.empty or frame["url"].isna().any() or frame["url"].duplicated().any():
        raise ValueError("Expected one crawl row per URL")
    flags = [audit(row) for row in frame.to_dict("records")]
    frame = frame.copy()
    frame["issues"] = ["; ".join(items) for items in flags]
    frame["issue_count"] = [len(items) for items in flags]
    frame["crawl_failure"] = [bool(items and items[0].startswith(("HTTP ", "Fetch "))) for items in flags]
    return frame
