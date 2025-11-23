import sys
import os
import logging
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.db.models import AnalysisResult, ScrapeJob, Competitor
from app.db.database import DATABASE_URL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def debug_query():
    logger.info(f"Connecting to: {DATABASE_URL}")
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()

    try:
        # Check tables
        logger.info("Checking tables...")
        with engine.connect() as conn:
            tables = conn.execute(text("SHOW TABLES")).fetchall()
            logger.info(f"Tables found: {tables}")

        # Try the query from the API
        logger.info("Running API query...")
        results = session.query(AnalysisResult, ScrapeJob, Competitor)\
            .join(ScrapeJob, AnalysisResult.job_id == ScrapeJob.id)\
            .join(Competitor, ScrapeJob.competitor_id == Competitor.id)\
            .all()
        
        logger.info(f"Query successful. Found {len(results)} results.")
        for analysis, job, competitor in results:
            logger.info(f"Row: {competitor.name} - {analysis.risk_score}")
            logger.info(f"Summary type: {type(analysis.summary)}")
            logger.info(f"Strategy type: {type(analysis.strategy)}")

    except Exception as e:
        logger.error(f"❌ Query failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        session.close()

if __name__ == "__main__":
    debug_query()
