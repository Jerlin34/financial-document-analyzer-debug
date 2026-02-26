# task.py

from crewai import Task
from agents import financial_analyst
from tools import FinancialDocumentTool

analyze_financial_document = Task(
    description="""
    Analyze the financial document located at: {file_path}

    User Query: {query}

    Steps:
    1. Extract key financial metrics (Revenue, Net Income, Operating Income, Cash Flow).
    2. Identify YoY trends if available.
    3. Highlight major business developments.
    4. Identify financial risks.
    5. Provide a structured summary.

    Only use data present in the document.
    Do NOT fabricate information.
    """,

    expected_output="""
    Provide structured output:

    - Revenue Summary
    - Profitability Analysis
    - Cash Flow Analysis
    - Business Highlights
    - Risks
    - Overall Financial Health Assessment
    """,

    agent=financial_analyst,
    tools=[FinancialDocumentTool()],
    async_execution=False,
)