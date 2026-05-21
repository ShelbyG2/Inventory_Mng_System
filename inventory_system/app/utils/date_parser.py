"""
// PARSE SEVERAL COMMON DATETIME/DATE STRING FORMATS INTO A NAIVE DATETIME OBJECT \
// RETURNS NONE IF PARSING FAILS
"""
import re
from datetime import datetime

def parse_date_loose(s: str):
    if not s:
        return None
    s = s.strip()
    if s.endswith("Z"):
        s = s[:-1]
    try:
        return datetime.fromisoformat(s)
    except Exception:
        pass
    
    fmts = ["%Y-%m-%dT%H:%M:%S","%Y-%m-%d %H:%M:%S","%Y-%m-%d"]
    for f in fmts:
        try:
            return datetime.strptime(s, f)
        except Exception:
            continue
            
    m = re.search(r"(\d{4}-\d{2}-\d{2})", s)
    if m:
        return datetime.strptime(m.group(1), "%Y-%m-%d")
    return None
