from langchain_core.tools import tool

from langchain_community.utilities import SQLDatabase

from rag import retriever
from config import llm


# --------------------------------------------------
# SQLite Database
# --------------------------------------------------

db = SQLDatabase.from_uri(
    "sqlite:///database/company.db"
)


# --------------------------------------------------
# PDF Retrieval Tool
# --------------------------------------------------

@tool
def retrieve_documents(query: str) -> str:
    """
    Search company PDF documents.
    Use this tool whenever information is likely to be in PDFs.
    """

    docs = retriever.invoke(query)

    if not docs:
        return "No relevant PDF information found."

    return "\n\n".join(
        doc.page_content
        for doc in docs
    )
    
@tool
def execute_sql(query: str) -> str:
    """
    Executes a SQL query on the company database.
    """

    try:


        result = db.run(query)


        return str(result)

    except Exception as e:
        return f"Database Error: {e}"
    
@tool
def web_search(question: str) -> str:
    """
    Placeholder for future web search.
    """

    return "WEB_SEARCH_NOT_IMPLEMENTED"
# --------------------------------------------------
# Tool List
# --------------------------------------------------

tools = [
    retrieve_documents,
    execute_sql,
    web_search
]