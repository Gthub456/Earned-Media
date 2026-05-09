from ...models import ReporterProfile, Article

def confidence_score(profile: ReporterProfile, articles: list[Article]) -> float:
    score = 35.0
    score += min(25.0, profile.article_count * 5)
    if articles:
        body_ratio = sum(1 for a in articles if a.body_text and len(a.body_text) > 100) / len(articles)
        byline_ratio = sum(1 for a in articles if a.reporter_id) / len(articles)
        score += body_ratio * 25
        score += byline_ratio * 10
    if profile.article_count < 3: score -= 15
    return round(max(0, min(100, score)), 2)
