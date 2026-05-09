import json
from ...models import PitchRecommendation

def recommendations_to_markdown(recs: list[PitchRecommendation]) -> str:
    parts=["# Earned Media Pitch Recommendations", "", "_Strategic fit scores are not guaranteed coverage predictions._"]
    for r in recs:
        card=json.loads(r.score_breakdown_json or "{}").get("pitch_card", {})
        parts += ["", f"## {card.get('reporter_name','Reporter')} — {card.get('outlet','Outlet')}", f"- Relevance: {r.relevance_score}", f"- Confidence: {r.confidence_score}", f"- Archetype: {r.recommended_pitch_archetype}", f"- Angle: {r.recommended_angle}", "- Subject lines:"]
        parts += [f"  - {s}" for s in json.loads(r.suggested_subject_lines_json or "[]")]
        parts += [f"- Rationale: {r.rationale}", f"- Caveat: {card.get('caveat','Use human judgment.')}" ]
    return "\n".join(parts)
