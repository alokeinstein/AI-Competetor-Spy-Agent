# AI Competitor Spy Agent

A production-minded MVP for monitoring competitor websites, extracting insights, and reporting via Slack and Notion.

## Features
- **Scraping**: Playwright + BeautifulSoup for dynamic content.
- **Ingestion**: Text extraction, metadata storage, and vector embeddings.
- **Analysis**: LLM-based summarization and strategy suggestions (Groq/OpenAI).
- **Orchestration**: LangGraph for robust workflows.
- **Reporting**: Slack alerts and Notion weekly reports.

## Quick Start (Local with MySQL)

1.  **Setup Database**:
    - Ensure your local MySQL is running.
    - Run the `schema.sql` script in MySQL Workbench.
    - Check your `.env` file has the correct credentials.

2.  **Run Application**:
    ```powershell
    ./run_local.ps1
    ```

3.  **Trigger Analysis**:
    Open a new terminal and run:
    ```powershell
    Invoke-RestMethod -Uri "http://localhost:8000/run" -Method Post -ContentType "application/json" -Body '{"urls": ["https://example.com"]}'
    ```

## Quick Start (Docker)
    ```bash
    docker-compose up -d
    ```

3.  **Run Demo**:
    ```bash
    ./run_local_demo.sh
    ```

## Documentation
- [TEACHING.md](TEACHING.md): Architecture and learning guide.
- [ETHICS.md](ETHICS.md): Scraping ethics and guidelines.
- [PROMPTS.md](PROMPTS.md): LLM prompts used in the system.
