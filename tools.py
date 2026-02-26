# tools.py

import os
from langchain_community.document_loaders import PyPDFLoader
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type

class PDFInput(BaseModel):
    path: str = Field(..., description="Path to the financial PDF document")

class FinancialDocumentTool(BaseTool):
    name: str = "Financial Document Reader"
    description: str = "Reads and extracts text from a financial PDF document."
    args_schema: Type[BaseModel] = PDFInput

    def _run(self, path: str):
        if not os.path.exists(path):
            return "File not found."

        loader = PyPDFLoader(path)
        docs = loader.load()

        full_text = ""
        for page in docs:
            full_text += page.page_content + "\n"

        return full_text