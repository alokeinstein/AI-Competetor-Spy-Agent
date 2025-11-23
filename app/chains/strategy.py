from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from typing import List
from app.core.llm import get_llm

class StrategyOutput(BaseModel):
    counter_strategies: List[str] = Field(description="3 suggested counter-strategies")

STRATEGY_TEMPLATE = """
Based on this competitor summary:
{summary}

Suggest 3 counter-strategies for our company.
Focus on:
1. Product differentiation.
2. Marketing counter-messaging.
3. Sales enablement (how to sell against them).

{format_instructions}
"""

class StrategyChain:
    def __init__(self):
        self.llm = get_llm(temperature=0.7)
        self.parser = JsonOutputParser(pydantic_object=StrategyOutput)
        self.prompt = PromptTemplate(
            input_variables=["summary"],
            template=STRATEGY_TEMPLATE,
            partial_variables={"format_instructions": self.parser.get_format_instructions()}
        )
        self.chain = self.prompt | self.llm | self.parser

    def run(self, summary: dict) -> dict:
        return self.chain.invoke({"summary": str(summary)})
