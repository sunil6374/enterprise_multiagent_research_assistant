import os
import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_cohere import CohereEmbeddings

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

load_dotenv()

try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except Exception:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    
try:
    COHERE_API_KEY = st.secrets["COHERE_API_KEY"]
except Exception:
    COHERE_API_KEY = os.getenv("COHERE_API_KEY")
    
# --------------------------------------------------
# Large Language Model
# --------------------------------------------------

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=GROQ_API_KEY,
    temperature=0
)

# ---------------------------------------------------------
# Embedding Model
# ---------------------------------------------------------

embeddings = CohereEmbeddings(
    model="embed-english-v3.0",
    cohere_api_key=COHERE_API_KEY
)

# ---------------------------------------------------------
# Project Configuration
# ---------------------------------------------------------

VECTOR_DB_PATH = "vectorstore"

DATABASE_URI = "sqlite:///database/company.db"

DATA_PATH = "data"

THREAD_ID = "enterprise_user"

TOP_K_DOCUMENTS = 4

ENABLE_WEB_SEARCH = True

ENABLE_STREAMING = True