from langchain_core.messages import HumanMessage

from state import State

from config import llm

from prompts import (
    document_prompt,
    database_prompt,
    web_prompt,
    report_prompt,
)

from router import route_question

from tools import (
    retrieve_documents,
    execute_sql,
    web_search,
)
# ==========================================================
# Coordinator
# ==========================================================

def coordinator_agent(state: State):

    question = state["messages"][-1].content

    route = route_question(question)
    print("=" * 50)
    print("QUESTION:", question)
    print("ROUTE:", route)
    print("=" * 50)

    return {
        "question": question,
        "route": route
    }


# ==========================================================
# Document Agent
# ==========================================================
def document_agent(state: State):

    question = state["question"]

    docs = retrieve_documents.invoke(
        {
            "question": question
        }
    )

    chain = document_prompt | llm

    response = chain.invoke(
        {
            "question": question,
            "context": docs
        }
    )

    return {
        "document_context": response.content
    }
    # ==========================================================
# Database Agent
# ==========================================================

def database_agent(state: State):

    question = state["question"]

    chain = database_prompt | llm

    sql = chain.invoke(
        {
            "question": question
        }
    ).content

    print("=" * 60)
    print("QUESTION:")
    print(question)

    print("=" * 60)
    print("GENERATED SQL:")
    print(sql)

    result = execute_sql.invoke(
        {
            "query": sql
        }
    )

    print("=" * 60)
    print("SQL RESULT:")
    print(result)
    print("=" * 60)

    return {
        "database_context": result
    }


# ==========================================================
# Web Agent
# ==========================================================

def web_agent(state: State):

    question = state["question"]

    result = web_search.invoke(
        {
            "question": question
        }
    )
    return {
        "web_context": result
    }


# ==========================================================
# Report Agent
# ==========================================================

def report_agent(state: State):

    chain = report_prompt | llm

    response = chain.invoke(
        {
            "question": state.get("question", ""),
            "document_context": state.get("document_context", ""),
            "database_context": state.get("database_context", ""),
            "web_context": state.get("web_context", "")
        }
    )
    return {
        "final_answer": response.content
    }