THEME_KEYWORDS = {
 "ai/automation": ["ai", "automation", "machine learning", "model", "algorithm"],
 "funding/growth": ["funding", "raised", "series", "growth", "revenue", "valuation"],
 "regulatory/policy": ["regulation", "policy", "law", "compliance", "ftc", "sec", "congress"],
 "customer behavior": ["consumer", "customer", "users", "adoption", "behavior", "demand"],
 "risk/crisis": ["risk", "breach", "crisis", "layoffs", "lawsuit", "security"],
 "local impact": ["local", "jobs", "community", "city", "regional"],
 "proprietary data/report": ["report", "survey", "data", "benchmark", "study", "index"],
 "competitor comparison": ["versus", "rival", "competitor", "market share", "compared"],
}

def detect_themes(text: str) -> list[dict]:
    low = text.lower(); found=[]
    for theme, terms in THEME_KEYWORDS.items():
        hits=[t for t in terms if t in low]
        if hits: found.append({"theme": theme, "score": min(1.0, len(hits)/3), "evidence_terms": hits})
    return sorted(found, key=lambda x: x["score"], reverse=True)
