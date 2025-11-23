from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from typing import List
from app.core.llm import get_llm

# TEACHING: We use Pydantic to define the expected output structure.
# This helps the LLM understand exactly what JSON format we want.

class SummaryOutput(BaseModel):
    summary_bullets: List[str] = Field(description="5 key bullet points summarizing the update")
    risk_score: int = Field(description="Risk score from 1-10")
    detected_strategy: str = Field(description="Inferred competitor strategy")

SUMMARY_TEMPLATE = """
You are a strategic competitor analyst.
Analyze the following text from a competitor's website:
{text}

Context from previous weeks:
{context}

Produce a 5-bullet summary of:
1. New features or products.
2. Pricing changes.
3. Marketing messaging shifts.
4. Key hiring updates (if any).
5. Overall sentiment.

{format_instructions}
"""

class SummarizerChain:
    def __init__(self):
        self.llm = get_llm(temperature=0.4)
        self.parser = JsonOutputParser(pydantic_object=SummaryOutput)
        self.prompt = PromptTemplate(
            input_variables=["text", "context"],
            template=SUMMARY_TEMPLATE,
            partial_variables={"format_instructions": self.parser.get_format_instructions()}
        )
        self.chain = self.prompt | self.llm | self.parser

    def run(self, text: str, context: str = "") -> dict:
        """
        Generates a summary from the text.
        """
        # Truncate text to fit context window if needed (simple heuristic)
        return self.chain.invoke({
            "text": text[:15000], 
            "context": context[:5000]
        })
