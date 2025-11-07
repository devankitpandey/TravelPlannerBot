MyTravelPlanner – AI Travel Assistant
=====================================

Overview
--------
MyTravelPlanner is an intelligent, agent-based travel assistant built using LangGraph, LangChain, and Ollama.
It classifies user queries, routes them to the right LLM or web search tool, and returns contextual travel answers such as trip ideas, web results, weather, and flight insights.

Features
--------
- LLM-Driven Routing (LangGraph router node chooses correct flow)
- Web Search Integration (DuckDuckGoSearchRun)
- Conversation History with context
- Modular Agents (Direct LLM, Web Search, Weather, etc.)
- Extendable graph structure
- Optional Streamlit chat UI with PostgreSQL message storage

Architecture
------------
User → Streamlit UI → FastAPI backend → LangGraph pipeline:
    START → router → load_history → (direct | web_search) → END

Tech Stack
----------
LangChain ............ LLM Orchestration
LangGraph ............ Graph-based flow control
Ollama ............... Local LLM backend (llama3.1:8b or other)
DuckDuckGoSearchRun .. Web Search Tool
FastAPI .............. Backend API
Streamlit ............ Chat UI
PostgreSQL ........... Persistent message store (optional)

Setup Instructions
------------------
1. Clone the repository:
       git clone https://github.com/<your-org>/MyTravelPlanner.git
       cd MyTravelPlanner

2. Create and activate virtual environment:
       python -m venv .venv
       source .venv/bin/activate        # Linux/Mac
       .venv\Scripts\activate           # Windows

3. Install dependencies:
       pip install -r requirements.txt

4. Start Ollama backend:
       ollama serve
       ollama pull llama3.1:8b
       ollama list

5. Create a .env file in project root:
       MODEL_HOST=http://localhost:11434
       MODEL_NAME=llama3.1:8b

6. Run backend:
       python -m services.llm_services
   or:
       uvicorn services.llm_services:app --host 0.0.0.0 --port 8000

7. (Optional) Run Streamlit chat UI:
       streamlit run ui/chat_ui.py

Graph Nodes Summary
-------------------
router        → Classifies the input into a route (direct | web_search)
load_history  → Updates the message history
direct        → Sends input to Ollama LLM for direct answer
web_search    → Performs DuckDuckGo search and summarizes output

Adding More Tools
-----------------
1. Create a new tool file under /services/tools/
2. Add a new node function in llm_services.py
3. Extend the ROUTES list and router logic

Example Query
-------------
User: I want to plan a family trip to Hong Kong in June
Router → web_search → DuckDuckGo tool → Summarized results returned

Example Output
--------------
Agent: June is warm and lively in Hong Kong!
- Visit Ocean Park and Victoria Peak
- Enjoy local markets and food
- Temperature ~29°C with light showers

Troubleshooting
---------------
ValueError: No data received from Ollama stream
  → Check MODEL_HOST or Ollama service.
TypeError: ChatState object not subscriptable
  → Add 'route' to ChatState definition.
ValidationError: SystemMessage content.str
  → AGENT_PROMPT contains nested templates; use plain strings.
TypeError: create_agent() takes 1-2 positional args
  → Older LangChain version; remove prompt argument or upgrade.
AttributeError: 'dict' object has no attribute 'route'
  → route_parser returns dict, normalize before accessing.

Project Structure
-----------------
MyTravelPlanner/
│
├── model/
│   ├── ChatState.py
│   ├── RouteDecision.py
│   └── llm_prompts.py
│
├── services/
│   ├── llm_services.py      # LangGraph workflow
│   ├── db_service.py        # PostgreSQL integration
│   └── tools/               # Future tools (weather, flights, etc.)
│
├── ui/
│   └── chat_ui.py           # Streamlit interface
│
├── requirements.txt
└── README.txt

Future Roadmap
--------------
- Add Weather Node (OpenWeather API)
- Add Flight and Hotel Nodes
- Redis caching for frequent lookups
- Docker & Kubernetes deployment
- Multi-tool planner (LangGraph parallel execution)

License
-------
MIT License © 2025 Finconic AI / MyTravelPlanner
Contributors: Finconic AI Team

