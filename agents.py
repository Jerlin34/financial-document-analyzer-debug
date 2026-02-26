# agents.py

import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM
from tools import FinancialDocumentTool

# Validate API Key
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in environment variables")

# Define LLM properly (FIXED)
llm = LLM(
    model="gpt-4o-mini",
    temperature=0.2
)

# Clean Financial Analyst Agent (FIXED PROMPTS)
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents accurately and provide structured insights based only on document data.",
    verbose=True,
    memory=False,
    backstory=(
        "You are a professional financial analyst. "
        "You analyze quarterly reports, financial statements, and corporate disclosures. "
        "You never fabricate information and only rely on the provided document."
    ),
    tools=[FinancialDocumentTool()],
    llm=llm,
    allow_delegation=False
)