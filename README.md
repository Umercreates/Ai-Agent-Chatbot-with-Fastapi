# AI Agent Chatbot with FastAPI, LangGraph & Streamlit

A full-stack AI chatbot application built using **FastAPI**, **LangGraph**, **Streamlit**, and multiple LLM providers (**OpenAI & Groq**).  
The project allows users to interact with intelligent AI agents, optionally enhanced with **web search** using Tavily.

---

## Features

- 🔁 Multi-LLM support (OpenAI & Groq)
- 🧠 LangGraph ReAct Agent
- 🌐 Optional Web Search (Tavily)
- 🖥️ Streamlit Frontend UI
- ⚡ FastAPI Backend
- 🧩 Modular & scalable architecture
- 🔐 Environment-based API key management
- 📦 Pipenv dependency management

---

## Project Architecture

```

User
└── Streamlit Frontend (frontend.py)
└── FastAPI Backend (backend.py)
└── LangGraph AI Agent (ai_agent.py)
├── OpenAI / Groq LLM
└── Tavily Search Tool (optional)

```

---

## 📂 Project Structure

```

ai-agent-chatbot-with-fastapi/
│
├── frontend.py        # Streamlit UI
├── backend.py         # FastAPI backend server
├── ai_agent.py        # AI Agent logic (LangGraph)
├── Pipfile
├── Pipfile.lock
├── .env               # API keys (not committed)
└── README.md

````

---

## Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_key
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
````



Frontend will open at:

```
http://localhost:8501
```

---

## How It Works

1. User enters a query in Streamlit UI
2. Frontend sends request to FastAPI backend
3. Backend validates input using Pydantic
4. LangGraph agent is created dynamically
5. Selected LLM (OpenAI or Groq) processes query
6. Optional Tavily search is used (OpenAI only)
7. Final response is returned to the UI

---

## Supported Models

### OpenAI

* `gpt-4o-mini` (supports web search)

### Groq

* `llama-3.3-70b-versatile`
* `mixtral-8x7b-32768`




## Author

**Muhammad Umer Shahzad**
