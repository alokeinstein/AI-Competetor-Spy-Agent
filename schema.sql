-- Create Database
CREATE DATABASE IF NOT EXISTS competitor_spy;
USE competitor_spy;

-- Table: competitors
-- Stores the list of competitor websites we want to track.
CREATE TABLE IF NOT EXISTS competitors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    url VARCHAR(255) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table: scrape_jobs
-- Tracks each time we run the scraper for a competitor.
CREATE TABLE IF NOT EXISTS scrape_jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    competitor_id INT NOT NULL,
    status VARCHAR(50) DEFAULT 'pending', -- e.g., 'pending', 'completed', 'failed'
    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    raw_html_path VARCHAR(500), -- Path to where we saved the raw HTML file (optional)
    FOREIGN KEY (competitor_id) REFERENCES competitors(id) ON DELETE CASCADE
);

-- Table: page_contents
-- Stores the actual text content extracted from specific pages found during the job.
CREATE TABLE IF NOT EXISTS page_contents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_id INT NOT NULL,
    url VARCHAR(500) NOT NULL,
    title VARCHAR(500),
    text_content LONGTEXT, -- Using LONGTEXT for potentially large page content
    page_type VARCHAR(50), -- e.g., 'pricing', 'blog', 'landing'
    FOREIGN KEY (job_id) REFERENCES scrape_jobs(id) ON DELETE CASCADE
);

-- Table: analysis_results
-- Stores the GenAI analysis (summary, strategy) for a specific job.
CREATE TABLE IF NOT EXISTS analysis_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_id INT NOT NULL,
    summary JSON, -- Stores the 5-bullet summary as a JSON array/object
    strategy JSON, -- Stores the counter-strategies as JSON
    risk_score INT, -- 1-10
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (job_id) REFERENCES scrape_jobs(id) ON DELETE CASCADE
);

-- Example Data (Optional - Run this if you want some dummy data)
-- INSERT INTO competitors (name, url) VALUES ('Example Corp', 'https://example.com');
