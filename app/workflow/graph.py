from typing import TypedDict, List, Annotated
import operator
from langgraph.graph import StateGraph, END
from app.scraper.playwright_scraper import Scraper
from app.ingestion.processor import IngestionProcessor
from app.chains.summarizer import SummarizerChain
from app.chains.strategy import StrategyChain
from app.reporting.notifier import Notifier
import logging
import asyncio

logger = logging.getLogger(__name__)

# TEACHING: This is the "State" of our graph.
# It flows from one node to the next, accumulating data.
class AgentState(TypedDict):
    urls: List[str]
    scraped_data: Annotated[List[dict], operator.add] # Append new data
    summaries: Annotated[List[dict], operator.add]
    final_report: str

# Node Functions

async def scrape_node(state: AgentState):
    """Scrapes all URLs in the state."""
    urls = state["urls"]
    scraper = Scraper()
    results = []
    
    # TEACHING: We scrape sequentially here for simplicity, 
    # but in production you might want to do this in parallel with asyncio.gather.
    try:
        await scraper.start()
        for url in urls:
            data = await scraper.scrape_url(url)
            if data:
                results.append(data)
    finally:
        await scraper.stop()
        
    return {"scraped_data": results}

def process_node(state: AgentState):
    """Ingests scraped data into Vector DB."""
    processor = IngestionProcessor()
    for item in state["scraped_data"]:
        # Clean text
        text = processor.clean_html(item["html"])
        item["clean_text"] = text
        
        # Store in Vector DB
        processor.process_and_store(text, {"url": item["url"], "title": item["title"]})
        
    return {"scraped_data": state["scraped_data"]} # Pass through with added clean_text

def analyze_node(state: AgentState):
    """Runs GenAI analysis on the processed data."""
    summarizer = SummarizerChain()
    strategy = StrategyChain()
    processor = IngestionProcessor()
    
    summaries = []
    
    for item in state["scraped_data"]:
        # RAG: Retrieve context
        # We search for similar docs but exclude the one we just added (in a real system we'd filter by date)
        # For this MVP, we just get top 3 similar chunks.
        similar_docs = processor.search_similar(item["clean_text"][:1000], k=3)
        context = "\n".join([doc.page_content for doc in similar_docs])
        
        # Summarize
        summary_result = summarizer.run(item["clean_text"], context)
        
        # Strategy
        strategy_result = strategy.run(summary_result)
        
        # Combine
        full_analysis = {
            "url": item["url"],
            "title": item["title"],
            **summary_result,
            **strategy_result
        }
        summaries.append(full_analysis)
        
    return {"summaries": summaries}

def report_node(state: AgentState):
    """Formats and sends the report."""
    notifier = Notifier()
    summaries = state["summaries"]
    
    # TEACHING: Save results to MySQL Database
    from app.db.database import SessionLocal
    from app.db.models import Competitor, ScrapeJob, AnalysisResult, PageContent
    
    db = SessionLocal()
    try:
        for s in summaries:
            # 1. Find or Create Competitor
            competitor = db.query(Competitor).filter(Competitor.url == s['url']).first()
            if not competitor:
                competitor = Competitor(name=s['title'] or "Unknown", url=s['url'])
                db.add(competitor)
                db.commit()
                db.refresh(competitor)
            
            # 2. Create Scrape Job
            job = ScrapeJob(competitor_id=competitor.id, status="completed")
            db.add(job)
            db.commit()
            db.refresh(job)
            
            # 3. Save Analysis Result
            analysis = AnalysisResult(
                job_id=job.id,
                summary=s, # Stores the whole dict including bullets
                strategy={"counter_strategies": s['counter_strategies']},
                risk_score=s['risk_score']
            )
            db.add(analysis)
            db.commit()
            
            logger.info(f"Saved analysis for {s['url']} to database.")
            
    except Exception as e:
        logger.error(f"Failed to save to DB: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

    report_lines = ["*Weekly Competitor Report*"]
    
    for s in summaries:
        report_lines.append(f"\n*Competitor*: {s['title']} ({s['url']})")
        report_lines.append(f"*Risk Score*: {s['risk_score']}/10")
        report_lines.append("*Summary*:")
        for bullet in s['summary_bullets']:
            report_lines.append(f"- {bullet}")
        report_lines.append("*Suggested Strategy*:")
        for strat in s['counter_strategies']:
            report_lines.append(f"- {strat}")
            
    final_report = "\n".join(report_lines)
    
    # Send to Slack
    notifier.send_slack_alert(final_report)
    
    # Send to Notion (Title + Content)
    notifier.create_notion_page("Weekly Competitor Report", final_report)
    
    return {"final_report": final_report}

# Graph Construction
workflow = StateGraph(AgentState)

workflow.add_node("scrape", scrape_node)
workflow.add_node("process", process_node)
workflow.add_node("analyze", analyze_node)
workflow.add_node("report", report_node)

workflow.set_entry_point("scrape")

workflow.add_edge("scrape", "process")
workflow.add_edge("process", "analyze")
workflow.add_edge("analyze", "report")
workflow.add_edge("report", END)

app_graph = workflow.compile()
