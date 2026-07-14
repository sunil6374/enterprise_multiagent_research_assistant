import streamlit as st

from langchain_core.messages import HumanMessage

from graph import graph
from memory import get_config


# ==========================================================
# Streamlit Page
# ==========================================================

st.set_page_config(
    page_title="Enterprise Multi-Agent Research Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise Multi-Agent Research Assistant")
st.markdown(
    """
Ask questions about:

- 📄 Company Documents
- 🗄️ Company Database
- 🌐 Web Search
"""
)

# ==========================================================
# Session State
# ==========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "enterprise_user"

# ==========================================================
# Display Chat History
# ==========================================================

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

# ==========================================================
# User Input
# ==========================================================

question = st.chat_input("Ask your question...")

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.spinner("Thinking..."):

        result = graph.invoke(

            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },

            config=get_config(
                st.session_state.thread_id
            )

        )

    answer = result.get(
        "final_answer",
        "I couldn't find an answer."
    )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):
        st.markdown(answer)
