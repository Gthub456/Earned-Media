import re
SOURCE_TYPES = {"founder/CEO": ["founder", "ceo", "chief executive"], "analyst": ["analyst"], "academic": ["professor", "researcher", "university"], "customer": ["customer", "client"], "investor": ["investor", "partner at"], "regulator/policymaker": ["regulator", "senator", "commissioner", "policymaker"], "industry association": ["association", "trade group"], "employee/labor source": ["employee", "worker", "union"], "consumer/user": ["user", "consumer"]}

def extract_quoted_sources(text: str) -> list[dict]:
    sources=[]
    for m in re.finditer(r'"[^"\n]{20,300}"\s*,?\s*(?:said|says|according to)\s+([^\.]{3,100})', text, flags=re.I):
        speaker=m.group(1).strip()
        low=speaker.lower(); st="unknown"
        for typ, terms in SOURCE_TYPES.items():
            if any(t in low for t in terms): st=typ; break
        sources.append({"speaker": speaker, "source_type": st})
    for typ, terms in SOURCE_TYPES.items():
        if any(t in text.lower() for t in terms) and not any(s["source_type"] == typ for s in sources):
            sources.append({"speaker": typ, "source_type": typ})
    return sources[:20]
