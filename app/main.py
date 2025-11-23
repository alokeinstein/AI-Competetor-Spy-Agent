from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import List
from app.workflow.graph import app_graph
import logging
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Competitor Spy Agent")

class RunRequest(BaseModel):
    urls: List[str]

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Competitor Spy Agent is ready."}

async def run_workflow(urls: List[str]):
    """Runs the LangGraph workflow in the background."""
    logger.info(f"Starting workflow for {urls}")
    try:
        # TEACHING: We invoke the graph with the initial state.
        # The graph will handle the rest (Scrape -> Process -> Analyze -> Report).
        result = await app_graph.ainvoke({"urls": urls, "scraped_data": [], "summaries": []})
        logger.info("Workflow completed successfully.")
        logger.info(f"Final Report: {result.get('final_report')}")
    except Exception as e:
        logger.error(f"Workflow failed: {e}")

from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from fastapi import Depends
from app.db.database import get_db
from app.db.models import AnalysisResult, ScrapeJob, Competitor

# Mount static files (Frontend)
app.mount("/dashboard", StaticFiles(directory="app/static", html=True), name="static")

@app.get("/api/results")
def get_results(db: Session = Depends(get_db)):
    """
    Fetches all analysis results joined with job and competitor info.
    """
    try:
        results = db.query(AnalysisResult, ScrapeJob, Competitor)\
            .join(ScrapeJob, AnalysisResult.job_id == ScrapeJob.id)\
            .join(Competitor, ScrapeJob.competitor_id == Competitor.id)\
            .all()
        
        data = []
        for analysis, job, competitor in results:
            data.append({
                "competitor": competitor.name,
                "url": competitor.url,
                "scraped_at": job.scraped_at,
                "risk_score": analysis.risk_score,
                "summary": analysis.summary,
                "strategy": analysis.strategy
            })
        return data
    except Exception as e:
        logger.error(f"Error fetching results: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/run")
async def trigger_run(request: RunRequest, background_tasks: BackgroundTasks):
    """
    Triggers a competitor analysis run.
    """
    if not request.urls:
        raise HTTPException(status_code=400, detail="No URLs provided")
        
    # TEACHING: We use BackgroundTasks so the API returns immediately.
    # The user doesn't have to wait for the scraping to finish.
    background_tasks.add_task(run_workflow, request.urls)
    
    return {"status": "accepted", "message": "Analysis started in background."}
