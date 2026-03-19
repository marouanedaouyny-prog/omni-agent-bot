🤖 Project: OmniAgent - Multi-Agent AI Automation System
Architecture Overview
┌─────────────────────────────────────────────────────────────────────┐
│                        OmniAgent System                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌──────────────┐    ┌─────────────────────────────────────────┐   │
│  │   Frontend   │    │            API Layer (FastAPI)          │   │
│  │  (React/UI)  │◄──►│         Task Router / WebSocket         │   │
│  └──────────────┘    └─────────────────┬───────────────────────┘   │
│                                      │                               │
│                                      ▼                               │
│  ┌─────────────────────────────────────────────────────────────────┐│
│  │              🤖 Orchestrator Agent (Manager)                    ││
│  │     (Gemini 2.5 Flash - Task decomposition & delegation)       ││
│  └─────────────────────────┬───────────────────────────────────────┘│
│                            │                                          │
│          ┌─────────────────┼─────────────────┐                       │
│          ▼                 ▼                 ▼                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │  Planner     │  │   Executor   │  │  Research    │              │
│  │   Agent      │  │    Agent     │  │   Agent      │              │
│  │ (Gemini)     │  │  (Gemini)    │  │  (Gemini)    │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                 │                 │                        │
│         └─────────────────┼─────────────────┘                        │
│                           ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐│
│  │                    🔧 Tool Registry                             ││
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────────┐  ││
│  │  │ FileOps  │ │ ShellCmd │ │ Browser  │ │ CodeExecutor    │  ││
│  │  │ Tool     │ │  Tool    │ │  Tool    │ │    Tool         │  ││
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────────────┘  ││
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────────┐  ││
│  │  │ WebSearch │ │  RAG     │ │  API     │ │  Memory         │  ││
│  │  │  Tool    │ │  Tool    │ │  Tool    │ │    Tool         │  ││
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────────────┘  ││
│  └─────────────────────────────────────────────────────────────────┘│
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
Technology Stack
Component	Technology	Reason
Multi-Agent Framework	Mainframe Orchestra	LiteLLM integration (100+ models), production-ready, clean orchestration
LLM Brain	Gemini 2.5 Flash	Fast, cheap, good reasoning, already configured
Browser Automation	Playwright + browser-use	Most capable, AI-friendly, computer-use support
Web Search	DuckDuckGo/Tavily	Free, no API key needed
API Backend	FastAPI	Fast, async, WebSocket support
Frontend	React + Vite	Modern, fast development
Database	SQLite (dev) / PostgreSQL (prod)	For memory & task history
Vector DB	ChromaDB	For RAG/memory retrieval
Agent Definitions
1. Orchestrator Agent (Manager)
Role: Receives user tasks, decomposes into subtasks, delegates to specialized agents
Model: Gemini 2.5 Flash
Tools: Task delegation, status tracking
2. Planner Agent
Role: Analyzes requirements, creates execution plans
Model: Gemini 2.5 Flash
Tools: Reasoning, planning templates
3. Executor Agent
Role: Executes tasks using tools
Model: Gemini 2.5 Flash
Tools: All available tools (files, shell, browser, code)
4. Research Agent
Role: Gathers information from web, documents
Model: Gemini 2.5 Flash
Tools: Web search, web scraping
5. Review Agent
Role: Validates outputs, suggests improvements
Model: Gemini 2.5 Flash
Tools Implementation
Tool 1: File Operations
- read_file(path)
- write_file(path, content)
- list_directory(path)
- create_directory(path)
- delete_file(path)
- search_in_files(pattern, path)
Tool 2: Shell Commands
- execute_command(cmd, timeout=300)
- run_script(script_path)
- install_package(package_name)
Tool 3: Browser Control
- browse_url(url)
- click_element(selector)
- fill_form(data)
- extract_content(selector)
- take_screenshot()
Tool 4: Code Execution
- execute_python(code)
- execute_javascript(code)
- run_tests(path)
Tool 5: Web Search
- search_web(query, num_results=5)
- scrape_page(url)
Tool 6: Memory
- save_context(key, value)
- retrieve_context(key)
- search_memory(query)
Project Structure
omniagent/
├── frontend/                    # React UI
│   ├── src/
│   │   ├── components/          # TaskInput, TaskList, AgentStatus, Chat
│   │   ├── hooks/               # useAgent, useWebSocket
│   │   ├── pages/               # Home, Tasks, History, Settings
│   │   └── App.tsx
│   └── package.json
│
├── backend/                     # FastAPI
│   ├── agents/
│   │   ├── orchestrator.py      # Main manager agent
│   │   ├── planner.py           # Planning agent
│   │   ├── executor.py          # Execution agent
│   │   └── research.py          # Research agent
│   │
│   ├── tools/
│   │   ├── file_tools.py        # File operations
│   │   ├── shell_tools.py       # Shell commands
│   │   ├── browser_tools.py     # Playwright automation
│   │   ├── code_tools.py        # Code execution
│   │   ├── search_tools.py      # Web search
│   │   └── memory_tools.py      # Context memory
│   │
│   ├── core/
│   │   ├── agent_factory.py     # Create agents
│   │   ├── task_queue.py        # Task management
│   │   ├── llm_config.py        # Gemini setup
│   │   └── config.py            # Settings
│   │
│   ├── api/
│   │   ├── routes/
│   │   │   ├── tasks.py          # Task endpoints
│   │   │   └── agents.py         # Agent status
│   │   └── main.py               # FastAPI app
│   │
│   └── requirements.txt
│
├── .env                         # API keys
├── docker-compose.yml           # For deployment
└── README.md
Implementation Phases
Phase 1: Core Infrastructure (Week 1)
✅ Setup project structure
Configure Gemini API integration
Implement Orchestra framework integration
Create base agent classes
Phase 2: Tool Development (Week 2)
File operations tool
Shell command execution tool
Browser automation (Playwright)
Web search tool
Phase 3: Agent Implementation (Week 3)
Orchestrator agent
Planner agent
Executor agent
Research agent
Phase 4: API & Frontend (Week 4)
FastAPI backend with WebSocket
Task queue system
React frontend
Real-time status updates
Phase 5: Testing & Polish (Week 5)
Integration testing
Error handling
UI improvements
Documentation
Example Usage
# Via CLI
omniagent "Create a Python web scraper for news articles"

# Via API
curl -X POST http://localhost:8000/api/tasks \
  -d '{"task": "Build a todo app with React", "priority": "high"}'

# Via WebSocket (for real-time updates)
ws://localhost:8000/ws/tasks/{task_id}
Key Features
✅ Hierarchical Agents - Manager delegates to specialists
✅ Parallel Execution - Multiple agents work simultaneously
✅ Tool Registry - Extensible tool system
✅ Gemini Brain - Fast, cheap, powerful reasoning
✅ Browser Control - Full web automation
✅ File System Access - Read/write/execute
✅ Memory - Context persistence across tasks
✅ Real-time Updates - WebSocket progress streaming
✅ Web UI - Modern React interface

Questions Before Implementation
Deployment: Should I use Docker for the full stack?
Security: Should I add sandboxing for shell commands?
Persistence: Use SQLite now or PostgreSQL from start?
Scope: Start with CLI only, then add UI?
✅ Final Plan Approved
Based on your answers:

Deployment: Docker Compose
Scope: Full stack together
Security: Unrestricted shell access
Ready to Build
Once you confirm, I'll create:

Project Structure - Full stack with Docker
Backend (FastAPI) - Agents, tools, API
Frontend (React) - Web UI
Docker Setup - One-command deployment
Quick Start After Build:
# Start everything
docker-compose up

# Access
- Web UI: http://localhost:5173
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs

# Example task:
"Create a Python script that scrapes news from BBC and saves to file"
