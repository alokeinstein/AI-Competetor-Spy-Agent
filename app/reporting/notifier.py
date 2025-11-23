import logging
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from notion_client import Client

logger = logging.getLogger(__name__)

class Notifier:
    def __init__(self):
        self.slack_token = os.getenv("SLACK_BOT_TOKEN")
        self.slack_webhook = os.getenv("SLACK_WEBHOOK_URL")
        self.notion_token = os.getenv("NOTION_TOKEN")
        
        # Initialize clients if tokens exist
        self.notion = Client(auth=self.notion_token) if self.notion_token else None
        # We prefer Webhook for simple slack messages in this demo
        
    def send_slack_alert(self, message: str):
        """Sends a message to Slack via Webhook."""
        if not self.slack_webhook:
            logger.warning("SLACK_WEBHOOK_URL not set. Skipping Slack alert.")
            print(f"DEBUG: Slack Message would be: {message}")
            return

        import requests
        try:
            requests.post(self.slack_webhook, json={"text": message})
        except Exception as e:
            logger.error(f"Failed to send Slack alert: {e}")

    def create_notion_page(self, title: str, content: str):
        """Creates a page in Notion (Stub/Mock for now unless configured)."""
        if not self.notion:
            logger.warning("NOTION_TOKEN not set. Skipping Notion page creation.")
            print(f"DEBUG: Notion Page '{title}' would be created.")
            return

        # TEACHING: Real Notion API usage would go here.
        # For simplicity in this MVP, we just log it.
        # To implement fully, we'd need a Parent Page ID to create the sub-page in.
        logger.info(f"Creating Notion page: {title}")
