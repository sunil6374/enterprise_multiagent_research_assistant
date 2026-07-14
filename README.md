# 🤖 Enterprise Multi-Agent Research Assistant (A2A)

An enterprise-grade Multi-Agent AI Assistant built using **LangGraph**, **LangChain**, **Groq LLM**, **SQLite**, **RAG**, and **Streamlit**.

The system demonstrates how multiple specialized AI agents collaborate to answer user queries by intelligently routing requests to the appropriate data source and producing a unified professional response.

---

# 🚀 Features

- Multi-Agent Architecture
- Agent-to-Agent (A2A) Communication
- Intelligent Query Routing
- Retrieval-Augmented Generation (RAG)
- SQLite Database Querying
- Enterprise Report Generation
- Conversation Memory
- Streamlit Chat Interface
- Modular Enterprise Code Structure

---

# 🏗 Architecture

```
                    User
                      │
                      ▼
             Coordinator Agent
                      │
        ┌─────────────┼──────────────┐
        ▼             ▼              ▼
 Document Agent   Database Agent   Web Agent
        │             │              │
        └─────────────┼──────────────┘
                      ▼
                Report Agent
                      ▼
               Final Response
```

---

# 🧠 Agent Responsibilities

## Coordinator Agent

- Understands user intent
- Determines which specialist agents should execute
- Supports single-agent and multi-agent workflows

---

## Document Agent

Uses RAG over enterprise PDFs.

Examples:

- Company Policies
- HR Manual
- Employee Handbook
- Training Documents

---

## Database Agent

Generates SQL using LLM and retrieves information from the enterprise SQLite database.

Examples:

- Employee Details
- Office Locations
- Departments
- Projects
- Leave Records

---

## Web Agent

Retrieves external information whenever company knowledge is insufficient.

Examples:

- Latest AI News
- Government Regulations
- Public Information

---

## Report Agent

Combines outputs from all specialist agents into a single professional enterprise response.

---

# 🛠 Tech Stack

- Python
- LangGraph
- LangChain
- Groq LLM
- Chroma Vector Store
- SQLite
- Cohere Embeddings
- Streamlit
- PyPDF
- SQLAlchemy

---

# 📂 Project Structure

```
Enterprise Multi-Agent Research Assistant

│
├── app.py
├── graph.py
├── agents.py
├── router.py
├── prompts.py
├── tools.py
├── rag.py
├── config.py
├── state.py
├── memory.py
├── build_vectorstore.py
├── requirements.txt
│
├── data/
│     └── PDFs
│
├── database/
│     └── SQLite Database
│
└── README.md
```

---

# ⚙ Workflow

1. User asks a question.
2. Coordinator identifies the required specialist agent(s).
3. Specialist agents retrieve information.
4. Report Agent combines all retrieved knowledge.
5. Final enterprise response is generated.

---

# 💡 Example Queries

### Document

- What is the leave policy?
- Explain the company HR policy.
- Summarize the employee handbook.

---

### Database

- Show employee IDs.
- Where is the office located?
- List all departments.

---

### Web

- Latest AI regulations.
- Recent GenAI news.

---

### Multi-Agent

- Prepare an employee report using company policies and employee database.

---

# 🎯 Learning Highlights

This project demonstrates:

- Multi-Agent Systems
- Agent-to-Agent Communication
- LangGraph State Management
- RAG Pipelines
- SQL Generation using LLMs
- Enterprise AI Architecture
- Modular AI Design
- Conversation Memory

---

# 📸 Screenshots

(Add screenshots of your Streamlit application here.)

---

# Future Enhancements

- Parallel Agent Execution
- Human-in-the-Loop Approval
- MCP (Model Context Protocol)
- Multi-Database Support
- Authentication
- Role-Based Access
- Agent Monitoring Dashboard

---

# 👨‍💻 Author

**Sunil V**

AI | GenAI | Agentic AI | LangGraph | LLM Applications