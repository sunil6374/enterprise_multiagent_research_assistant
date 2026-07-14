from langchain_community.vectorstores import FAISS

from config import (
    embeddings,
    VECTOR_DB_PATH,
    TOP_K_DOCUMENTS
)

# ==========================================================
# Load Existing Vector Store
# ==========================================================

vectorstore = FAISS.load_local(
    VECTOR_DB_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

print("Vector Store Loaded")

# ==========================================================
# Retriever
# ==========================================================

retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={
        "k": TOP_K_DOCUMENTS
    }
)

print("Retriever Ready")