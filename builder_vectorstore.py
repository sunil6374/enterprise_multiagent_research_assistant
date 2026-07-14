import os
import shutil

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from config import (
    embeddings,
    DATA_PATH,
    VECTOR_DB_PATH
)

# ==========================================================
# Load Documents
# ==========================================================

print("\nLoading PDF documents...")

loader = PyPDFDirectoryLoader(DATA_PATH)

documents = loader.load()

print(f"Documents Loaded : {len(documents)}")

# ==========================================================
# Split Documents
# ==========================================================

print("\nSplitting documents...")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print(f"Chunks Created : {len(chunks)}")

# ==========================================================
# Remove Existing Vector Store
# ==========================================================

if os.path.exists(VECTOR_DB_PATH):

    shutil.rmtree(VECTOR_DB_PATH)

    print("\nOld Vector Store Deleted")

# ==========================================================
# Create New Vector Store
# ==========================================================

print("\nCreating Vector Store...")

vectorstore = FAISS.from_documents(
    chunks,
    embeddings
)

vectorstore.save_local(VECTOR_DB_PATH)

print("\nVector Store Saved Successfully!")

print(f"Location : {VECTOR_DB_PATH}")

print("\nBuild Complete!")