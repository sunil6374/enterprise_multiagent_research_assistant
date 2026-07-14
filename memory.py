from langgraph.checkpoint.memory import MemorySaver

# ==========================================================
# Enterprise Memory Manager
# ==========================================================

memory = MemorySaver()


# ==========================================================
# Default Thread Configuration
# ==========================================================

DEFAULT_THREAD_ID = "enterprise_user"


# ==========================================================
# Build Graph Configuration
# ==========================================================
def get_config(thread_id: str = DEFAULT_THREAD_ID):
    """
    Returns the LangGraph configuration
    required for conversation memory.
    """

    return {
        "configurable": {
            "thread_id": thread_id
        }
    }