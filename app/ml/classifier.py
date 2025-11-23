from langchain.prompts import PromptTemplate
from app.core.llm import get_llm
import logging

logger = logging.getLogger(__name__)

# TEACHING: This is a "Few-Shot Classifier".
# We give the LLM a few examples of what we want (Input -> Label)
# and then ask it to label the new input.

CLASSIFIER_TEMPLATE = """
Classify the following page text into one of these categories: [Landing Page, Pricing, Blog, Documentation, Careers, Other].

Example 1:
Text: "Get started for free. $10/mo for Pro. Enterprise plans available."
Label: Pricing

Example 2:
Text: "How to use our API to build bots. Authentication endpoints."
Label: Documentation

Example 3:
Text: "Join our team! We are hiring engineers."
Label: Careers

Text:
{text}

Label:
"""

class PageClassifier:
    def __init__(self):
        self.llm = get_llm(temperature=0)
        self.prompt = PromptTemplate(
            input_variables=["text"],
            template=CLASSIFIER_TEMPLATE
        )
        self.chain = self.prompt | self.llm

    def classify(self, text: str) -> str:
        """
        Classifies the page text.
        Truncates text to first 1000 chars to save tokens and speed up.
        """
        try:
            # TEACHING: We only send the first 1000 characters.
            # Usually the page type is obvious from the header/intro.
            truncated_text = text[:1000]
            response = self.chain.invoke({"text": truncated_text})
            return response.content.strip()
        except Exception as e:
            logger.error(f"Classification failed: {e}")
            return "Unknown"
