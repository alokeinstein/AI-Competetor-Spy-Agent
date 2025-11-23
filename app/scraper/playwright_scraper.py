import asyncio
import random
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import logging

# TEACHING: We use Playwright for scraping because it can handle JavaScript-rendered content.
# Many modern sites (React, Vue, etc.) don't show their full content in the initial HTML response.
# Playwright spins up a real (headless) browser to execute the JS.

logger = logging.getLogger(__name__)

class Scraper:
    def __init__(self):
        self.browser = None
        self.playwright = None

    async def start(self):
        """Starts the Playwright browser instance."""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=True)

    async def stop(self):
        """Stops the Playwright browser instance."""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

    async def scrape_url(self, url: str) -> dict:
        """
        Scrapes a single URL and returns the raw HTML and title.
        
        Args:
            url: The URL to scrape.
            
        Returns:
            dict: {"url": url, "html": str, "title": str}
        """
        if not self.browser:
            await self.start()

        page = await self.browser.new_page()
        
        # TEACHING: Set a realistic User-Agent so we don't look like a bot.
        # Some sites block requests that declare themselves as "HeadlessChrome".
        await page.set_extra_http_headers({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        })

        try:
            logger.info(f"Scraping {url}...")
            # TEACHING: 'networkidle' means wait until there are no network connections for at least 500ms.
            # This is a good heuristic for "page is fully loaded".
            await page.goto(url, wait_until="networkidle", timeout=60000)
            
            # TEACHING: Random sleep to mimic human behavior and avoid rate limits.
            await asyncio.sleep(random.uniform(1, 3))

            content = await page.content()
            title = await page.title()
            
            return {
                "url": url,
                "html": content,
                "title": title
            }
        except Exception as e:
            logger.error(f"Failed to scrape {url}: {e}")
            return None
        finally:
            await page.close()

# Helper function to run standalone
async def scrape_single(url: str):
    scraper = Scraper()
    try:
        result = await scraper.scrape_url(url)
        return result
    finally:
        await scraper.stop()
