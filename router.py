from config import llm
from prompts import coordinator_prompt


def route_question(question: str) -> list[str]:

    chain = coordinator_prompt | llm

    response = chain.invoke(
        {
            "question": question
        }
    )

    output = response.content.lower()

    routes = []

    if "document" in output:
        routes.append("document")

    if "database" in output:
        routes.append("database")
    if "web" in output:
        routes.append("web")

    if not routes:
        routes.append("document")

    return routes