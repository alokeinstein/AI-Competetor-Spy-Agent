from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from .database import Base

# TEACHING: These models define the structure of our database tables.
# SQLAlchemy will translate these classes into SQL 'CREATE TABLE' statements.

class Competitor(Base):
    __tablename__ = "competitors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    url = Column(String, unique=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ScrapeJob(Base):
    __tablename__ = "scrape_jobs"

    id = Column(Integer, primary_key=True, index=True)
    competitor_id = Column(Integer, ForeignKey("competitors.id"))
    status = Column(String)  # e.g., "pending", "completed", "failed"
    scraped_at = Column(DateTime(timezone=True), server_default=func.now())
    raw_html_path = Column(String, nullable=True) # Path to stored HTML file
    
class PageContent(Base):
    __tablename__ = "page_contents"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("scrape_jobs.id"))
    url = Column(String)
    title = Column(String, nullable=True)
    text_content = Column(Text) # Cleaned text
    page_type = Column(String, nullable=True) # e.g., "pricing", "blog"
    
class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("scrape_jobs.id"))
    summary = Column(JSON) # The 5-bullet summary
    strategy = Column(JSON) # The counter-strategy suggestions
    risk_score = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
