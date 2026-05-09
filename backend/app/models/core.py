from datetime import datetime, date
from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..database import Base


def now() -> datetime:
    return datetime.utcnow()


class Client(Base):
    __tablename__ = "clients"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    description: Mapped[str | None] = mapped_column(Text)
    website: Mapped[str | None] = mapped_column(String(500))
    industry: Mapped[str | None] = mapped_column(String(255))
    target_audience: Mapped[str | None] = mapped_column(Text)
    key_messages: Mapped[str | None] = mapped_column(Text)
    competitors: Mapped[str | None] = mapped_column(Text)
    excluded_topics: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    campaigns = relationship("CampaignBrief", back_populates="client")


class CampaignBrief(Base):
    __tablename__ = "campaign_briefs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), index=True)
    name: Mapped[str] = mapped_column(String(255))
    objective: Mapped[str | None] = mapped_column(Text)
    topic_keywords: Mapped[str | None] = mapped_column(Text)
    competitors: Mapped[str | None] = mapped_column(Text)
    target_outlets: Mapped[str | None] = mapped_column(Text)
    target_geographies: Mapped[str | None] = mapped_column(Text)
    date_range_start: Mapped[date | None] = mapped_column(Date)
    date_range_end: Mapped[date | None] = mapped_column(Date)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    client = relationship("Client", back_populates="campaigns")


class Outlet(Base):
    __tablename__ = "outlets"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    domain: Mapped[str | None] = mapped_column(String(255), index=True)
    category: Mapped[str | None] = mapped_column(String(255))
    geography: Mapped[str | None] = mapped_column(String(255))
    reporters = relationship("Reporter", back_populates="outlet")
    articles = relationship("Article", back_populates="outlet")


class Reporter(Base):
    __tablename__ = "reporters"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    normalized_name: Mapped[str] = mapped_column(String(255), index=True)
    outlet_id: Mapped[int | None] = mapped_column(ForeignKey("outlets.id"), index=True)
    bio: Mapped[str | None] = mapped_column(Text)
    beats: Mapped[str | None] = mapped_column(Text)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    social_urls: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    outlet = relationship("Outlet", back_populates="reporters")
    articles = relationship("Article", back_populates="reporter")


class Article(Base):
    __tablename__ = "articles"
    __table_args__ = (UniqueConstraint("canonical_url", name="uq_article_canonical_url"),)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(1000), index=True)
    url: Mapped[str] = mapped_column(String(1500))
    canonical_url: Mapped[str] = mapped_column(String(1500), index=True)
    outlet_id: Mapped[int | None] = mapped_column(ForeignKey("outlets.id"), index=True)
    reporter_id: Mapped[int | None] = mapped_column(ForeignKey("reporters.id"), index=True, nullable=True)
    author_raw: Mapped[str | None] = mapped_column(String(500))
    published_at: Mapped[datetime | None] = mapped_column(DateTime, index=True)
    body_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_provider: Mapped[str] = mapped_column(String(100), default="csv")
    language: Mapped[str] = mapped_column(String(20), default="en")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    outlet = relationship("Outlet", back_populates="articles")
    reporter = relationship("Reporter", back_populates="articles")
    analysis = relationship("ArticleAnalysis", back_populates="article", uselist=False)


class ArticleAnalysis(Base):
    __tablename__ = "article_analyses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    article_id: Mapped[int] = mapped_column(ForeignKey("articles.id"), unique=True, index=True)
    entities_json: Mapped[str | None] = mapped_column(Text)
    keywords_json: Mapped[str | None] = mapped_column(Text)
    themes_json: Mapped[str | None] = mapped_column(Text)
    quoted_sources_json: Mapped[str | None] = mapped_column(Text)
    sentiment_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    embedding_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    article = relationship("Article", back_populates="analysis")


class ReporterProfile(Base):
    __tablename__ = "reporter_profiles"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    reporter_id: Mapped[int] = mapped_column(ForeignKey("reporters.id"), index=True)
    date_range_start: Mapped[date | None] = mapped_column(Date)
    date_range_end: Mapped[date | None] = mapped_column(Date)
    top_keywords_json: Mapped[str | None] = mapped_column(Text)
    top_entities_json: Mapped[str | None] = mapped_column(Text)
    top_sources_json: Mapped[str | None] = mapped_column(Text)
    themes_json: Mapped[str | None] = mapped_column(Text)
    pitch_archetypes_json: Mapped[str | None] = mapped_column(Text)
    article_count: Mapped[int] = mapped_column(Integer, default=0)
    profile_summary: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    reporter = relationship("Reporter")


class PitchRecommendation(Base):
    __tablename__ = "pitch_recommendations"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), index=True)
    campaign_brief_id: Mapped[int] = mapped_column(ForeignKey("campaign_briefs.id"), index=True)
    reporter_id: Mapped[int] = mapped_column(ForeignKey("reporters.id"), index=True)
    relevance_score: Mapped[float] = mapped_column(Float)
    confidence_score: Mapped[float] = mapped_column(Float)
    score_breakdown_json: Mapped[str | None] = mapped_column(Text)
    recommended_angle: Mapped[str | None] = mapped_column(Text)
    recommended_pitch_archetype: Mapped[str | None] = mapped_column(String(255))
    evidence_to_provide: Mapped[str | None] = mapped_column(Text)
    avoid_these_angles: Mapped[str | None] = mapped_column(Text)
    suggested_subject_lines_json: Mapped[str | None] = mapped_column(Text)
    rationale: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=now)
    reporter = relationship("Reporter")
    client = relationship("Client")
    campaign = relationship("CampaignBrief")
