from typing import Annotated

from typing_extensions import TypedDict

from langgraph.graph.message import add_messages

class State(TypedDict):
    """
    Shared state exchanged between all agents.
    """

    # Conversation history
    messages: Annotated[list, add_messages]

    # Original user question
    question: str
    
    # Route to state
    route: list[str]

    # Retrieved information from PDFs
    document_context: str

    # Retrieved information from SQL database
    database_context: str
    # Results from Web Search
    
    web_context: str
    # Sources of information
    sources: list[str]

    # Final report produced by Report Agent
    final_answer: str