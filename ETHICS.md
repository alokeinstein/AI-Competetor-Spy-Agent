# ETHICS.md

## Responsible Scraping & AI Usage

Building a "Spy Agent" sounds cool, but it comes with responsibilities. Here are the rules we follow:

### 1. Respect `robots.txt`
Before scraping a site, we should check `domain.com/robots.txt`. If it says `Disallow: /`, we do not scrape it.
*   *Implementation*: Our scraper checks this file before proceeding.

### 2. Rate Limiting
Do not hammer a competitor's server. It's rude and can get your IP banned.
*   *Implementation*: We add a `time.sleep(random.uniform(1, 3))` between requests.

### 3. Data Privacy (PII)
We might accidentally scrape emails or phone numbers.
*   *Implementation*: We have a redaction function in `app/core/utils.py` that masks emails before saving to our database or logs.

### 4. Copyright
Facts are not copyrightable, but creative expression is.
*   **OK**: Extracting pricing data, feature lists, public announcements.
*   **NOT OK**: Copying their entire blog post and republishing it as your own.
*   *Usage*: We use the data for *internal analysis* only, which is generally considered fair use.

### 5. Transparency
If you are scraping heavily, identify your bot in the User-Agent string: `User-Agent: MyCompetitorBot/1.0 (+http://mydomain.com/bot)`.

## Legal Disclaimer
This code is for educational purposes. The author is not responsible for how you use it. Always consult with your legal team before scraping websites at scale.
