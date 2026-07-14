from langgraph.graph import StateGraph, START, END

from state import State
from memory import memory

from agents import (
    coordinator_agent,
    document_agent,
    database_agent,
    web_agent,
    report_agent,
)

# ==========================================================
# Graph
# ==========================================================

builder = StateGraph(State)

# ==========================================================
# Nodes
# ==========================================================
builder.add_node("coordinator", coordinator_agent)
builder.add_node("document", document_agent)
builder.add_node("database", database_agent)
builder.add_node("web", web_agent)
builder.add_node("report", report_agent)

# ==========================================================
# Router
# ==========================================================

def coordinator_router(state: State):

    route = state.get("route", [])

    if "document" in route:
        return "document"

    elif "database" in route:
        return "database"

    elif "web" in route:
        return "web"
    return "report"


def document_router(state: State):

    route = state.get("route", [])

    if "database" in route:
        return "database"

    elif "web" in route:
        return "web"

    return "report"


def database_router(state: State):

    route = state.get("route", [])

    if "web" in route:
        return "web"
    return "report"


# ==========================================================
# Edges
# ==========================================================

builder.add_edge(
    START,
    "coordinator"
)

builder.add_conditional_edges(
    "coordinator",
    coordinator_router
)

builder.add_conditional_edges(
    "document",
    document_router
)

builder.add_conditional_edges(
    "database",
    database_router
)

builder.add_edge(
    "web",
    "report"
)

builder.add_edge(
    "report",
    END
)

# ==========================================================
# Compile
# ==========================================================

graph = builder.compile(
    checkpointer=memory
)
