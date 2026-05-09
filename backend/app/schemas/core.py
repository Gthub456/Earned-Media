from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field


class ClientBase(BaseModel):
    name: str
    description: str | None = None
    website: str | None = None
    industry: str | None = None
    target_audience: str | None = None
    key_messages: str | None = None
    competitors: str | None = None
    excluded_topics: str | None = None

class ClientCreate(ClientBase): pass
class ClientUpdate(ClientBase):
    name: str | None = None
class ClientRead(ClientBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime

class CampaignBase(BaseModel):
    client_id: int
    name: str
    objective: str | None = None
    topic_keywords: str | None = None
    competitors: str | None = None
    target_outlets: str | None = None
    target_geographies: str | None = None
    date_range_start: date | None = None
    date_range_end: date | None = None
class CampaignCreate(CampaignBase): pass
class CampaignRead(CampaignBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime

class ArticleRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    url: str
    canonical_url: str
    outlet_id: int | None
    reporter_id: int | None
    author_raw: str | None
    published_at: datetime | None
    body_text: str | None
    summary: str | None
    source_provider: str
    language: str

class ArticleSearchRequest(BaseModel):
    provider: str = Field(default="gdelt", pattern="^(gdelt|newsapi|rss)$")
    query: str | None = None
    feed_urls: list[str] = []
    date_from: date | None = None
    date_to: date | None = None
    limit: int = 25

class ReporterRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    normalized_name: str
    outlet_id: int | None
    bio: str | None
    beats: str | None
    email: str | None
    social_urls: str | None
    created_at: datetime

class ReporterProfileRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    reporter_id: int
    date_range_start: date | None
    date_range_end: date | None
    top_keywords_json: str | None
    top_entities_json: str | None
    top_sources_json: str | None
    themes_json: str | None
    pitch_archetypes_json: str | None
    article_count: int
    profile_summary: str | None
    created_at: datetime

class AnalysisRunRequest(BaseModel):
    reporter_id: int | None = None

class RecommendationGenerateRequest(BaseModel):
    campaign_brief_id: int
    reporter_ids: list[int] | None = None

class RecommendationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    client_id: int
    campaign_brief_id: int
    reporter_id: int
    relevance_score: float
    confidence_score: float
    score_breakdown_json: str | None
    recommended_angle: str | None
    recommended_pitch_archetype: str | None
    evidence_to_provide: str | None
    avoid_these_angles: str | None
    suggested_subject_lines_json: str | None
    rationale: str | None
    created_at: datetime
