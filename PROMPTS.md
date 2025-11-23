# PROMPTS.md

This file documents the LLM prompts used in the system.

## 1. Summarization Prompt
**Used in**: `app/chains/summarizer.py`
**Goal**: Extract key insights from the scraped text.

```text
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

Format as a JSON object with keys: "summary_bullets", "risk_score" (1-10), "detected_strategy".
```

## 2. Counter-Strategy Prompt
**Used in**: `app/chains/strategy.py`
**Goal**: Suggest actions based on the summary.

```text
Based on this competitor summary:
{summary}

Suggest 3 counter-strategies for our company.
Focus on:
1. Product differentiation.
2. Marketing counter-messaging.
3. Sales enablement (how to sell against them).
```

## 3. Classification (Few-Shot)
**Used in**: `app/ml/classifier.py`
**Goal**: Categorize the page type.

```text
Classify the following page text into one of: [Landing Page, Pricing, Blog, Documentation, Careers].

Example 1:
Text: "Get started for free. $10/mo for Pro."
Label: Pricing

Example 2:
Text: "How to use our API to build bots."
Label: Documentation

Text:
{text}

Label:
```

## Tuning Tips
*   **Context Window**: If the scraped text is too long, we truncate it to the first 4000 tokens.
*   **Temperature**: We use `temperature=0` for classification (deterministic) and `temperature=0.4` for summarization (slightly creative but grounded).
