import csv, io, json
from ...models import PitchRecommendation

def recommendations_to_csv(recs: list[PitchRecommendation]) -> str:
    buf=io.StringIO(); w=csv.writer(buf)
    w.writerow(["id","reporter_id","relevance_score","confidence_score","archetype","angle","subject_lines","rationale"])
    for r in recs: w.writerow([r.id,r.reporter_id,r.relevance_score,r.confidence_score,r.recommended_pitch_archetype,r.recommended_angle,"; ".join(json.loads(r.suggested_subject_lines_json or "[]")),r.rationale])
    return buf.getvalue()
