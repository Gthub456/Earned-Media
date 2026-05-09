MAP = {"proprietary data/report":"Proprietary data + trend", "regulatory/policy":"Regulatory implications", "funding/growth":"Funding/growth milestone", "customer behavior":"Consumer behavior shift", "risk/crisis":"Risk/crisis mitigation", "local impact":"Local economic impact", "competitor comparison":"Competitor displacement", "ai/automation":"Expert reaction to breaking news"}

def recommend_archetypes(themes: list[dict]) -> list[str]:
    out=[]
    for t in themes:
        name = t.get("theme") if isinstance(t, dict) else str(t)
        if name in MAP and MAP[name] not in out: out.append(MAP[name])
    return (out + ["Benchmark report", "Contrarian founder POV", "Customer case study"])[:3]
