# TEACHING.md

## Welcome to the AI Competitor Spy Agent!

This project is designed to teach you how to build a production-ready GenAI application. It's not just a demo; it's a scaffold for learning.

## Architecture Overview

The system follows a "Pipeline" architecture, orchestrated by **LangGraph**.

```mermaid
graph TD
    A[Start] --> B[Scrape Competitor URLs];
    B --> C[Extract Text & Metadata];
    C --> D[Generate Embeddings & Store in Vector DB];
    D --> E[Retrieve Relevant History (RAG)];
    E --> F[Analyze with LLM (Summary & Strategy)];
    F --> G[Generate Report];
    G --> H[Notify (Slack & Notion)];
    H --> I[End];
```

### Key Components

1.  **Scraper (`app/scraper`)**: Uses **Playwright** to render JavaScript-heavy websites (like modern landing pages) and **BeautifulSoup** to parse the HTML into clean text. We choose Playwright over `requests` because many sites load content dynamically.
2.  **Ingestion (`app/ingestion`)**:
    *   **Text Extraction**: Cleans up the raw HTML.
    *   **Embeddings**: Converts text into numerical vectors using a model (e.g., `all-MiniLM-L6-v2` or OpenAI).
    *   **Vector DB (Chroma)**: Stores these vectors so we can find "similar" past content later.
3.  **GenAI (`app/chains`)**: Uses **LangChain** to construct prompts. We use a "Retrieval Augmented Generation" (RAG) approach: we give the LLM the new content + relevant past content to spot trends.
4.  **Orchestration (`app/workflow`)**: **LangGraph** manages the state. It ensures that if scraping fails, we don't try to analyze. It handles the flow of data from one step to the next.
5.  **Reporting (`app/reporting`)**: Connects to external APIs (Slack, Notion) to deliver the value.

## Core Flows

### Weekly Report Flow
1.  **Trigger**: Scheduled job or manual API call.
2.  **Scrape**: The agent visits the list of competitor URLs.
3.  **Process**: Content is saved to the database.
4.  **Analyze**: The LLM looks at the new content and compares it with the last week's data (retrieved from Vector DB).
5.  **Report**: A summary is formatted and sent to Notion/Slack.

## Exercises for You

1.  **Switch Embedding Provider**: Currently, we use local HuggingFace embeddings. Try switching to OpenAI embeddings in `app/ingestion/processor.py`.
2.  **Add a New Classifier**: In `app/ml/classifier.py`, add a rule to detect if a page is a "Pricing Page" or a "Blog Post".
3.  **Dashboard**: Build a simple Streamlit dashboard to view the collected data in `data/`.

## How to Run

### Prerequisites
*   Docker & Docker Compose
*   Python 3.11+

### Commands
*   **Start Services**: `docker-compose up -d` (Starts Postgres & Chroma)
*   **Run Demo**: `./run_local_demo.sh`
*   **Run Tests**: `pytest`
*   **View Traces**: Log in to [LangSmith](https://smith.langchain.com/) to see your agent's thought process.

## Debugging
If something breaks, check the logs in `app.log`. We use structured logging to help you trace what happened.
