import re
ENTITY_PATTERNS = {"MONEY": r"\$[0-9][0-9,.]*(?:\s?(?:million|billion|m|bn))?", "DATE": r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4}|\b20\d{2}\b", "ORG": r"\b[A-Z][A-Za-z0-9&.\-]+(?:\s+[A-Z][A-Za-z0-9&.\-]+){0,3}\s(?:Inc|Corp|Corporation|Labs|AI|Bank|Group|University|Association|Agency|Commission)\b", "PERSON": r"\b[A-Z][a-z]+\s+[A-Z][a-z]+\b"}

def extract_entities(text: str) -> dict[str, list[str]]:
    out={}
    for label, pat in ENTITY_PATTERNS.items():
        vals=[]
        for m in re.findall(pat, text):
            val = m if isinstance(m, str) else " ".join(m)
            if val not in vals: vals.append(val)
        out[label]=vals[:25]
    return out

def detect_companies(text: str) -> list[str]:
    ents = extract_entities(text).get("ORG", [])
    ticker_like = re.findall(r"\b[A-Z][A-Za-z]+(?:AI|Tech|Labs|Health|Energy|Data)\b", text)
    return list(dict.fromkeys(ents + ticker_like))[:25]
