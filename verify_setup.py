import sys
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_imports():
    logger.info("Checking imports...")
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import pymysql
        import playwright
        import langchain
        import chromadb
        logger.info("✅ All major dependencies imported successfully.")
    except ImportError as e:
        logger.error(f"❌ Import failed: {e}")
        sys.exit(1)

def check_db_connection():
    logger.info("Checking database connection...")
    try:
        from app.db.database import engine
        from sqlalchemy import text
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            logger.info("✅ Database connection successful.")
    except Exception as e:
        logger.error(f"❌ Database connection failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    check_imports()
    check_db_connection()
