# OmniAgent Quick Start Guide

## 🚀 One-Minute Setup

### 1. Clone & Configure
```bash
cd omniagent
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

### 2. Run with Docker (Easiest)
```bash
docker-compose up --build
```

Visit:
- **UI**: http://localhost:5173
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs

---

## 📋 Prerequisites

### Option A: Docker (Recommended)
- Docker Desktop installed
- 4GB RAM minimum
- Internet connection

### Option B: Local Development
- Python 3.11+
- Node.js 18+
- npm or yarn

---

## 🔧 Installation Methods

### Method 1: Docker Compose (5 minutes)

```bash
# 1. Setup
docker-compose up --build

# 2. Wait for services to start
# Backend API: http://localhost:8000
# Frontend UI: http://localhost:5173
# Swagger Docs: http://localhost:8000/docs

# 3. Test the API
curl http://localhost:8000/health
```

### Method 2: Local Backend + Frontend (10 minutes)

**Backend Setup:**
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn api.main:app --reload
# API running on http://localhost:8000
```

**Frontend Setup (new terminal):**
```bash
cd frontend
npm install
npm run dev
# UI running on http://localhost:5173
```

### Method 3: Using CLI Helper

```bash
# Setup
python cli.py setup --local

# Run
python cli.py run --docker
# or
python cli.py run --backend
python cli.py run --frontend  # in separate terminal
```

---

## 🎯 First Task: Create a Todo App

### Via Web UI

1. Open http://localhost:5173
2. Enter task: `"Create a React todo app with add/complete/delete features"`
3. Click Submit
4. Watch the agent work in real-time via WebSocket

### Via API

```bash
# Create task
curl -X POST http://localhost:8000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"description": "Create a React todo app", "priority": 1}'

# Get task status
curl http://localhost:8000/api/tasks/{task_id}

# List all tasks
curl http://localhost:8000/api/tasks

# WebSocket for real-time updates
wscat -c ws://localhost:8000/ws/tasks/{task_id}
```

### Via CLI

```bash
# Using Python script (future)
python omniagent.py "Create a Python web scraper"
```

---

## 🤖 Understanding the Agents

```
Your Task
              ↓
      Orchestrator Agent
      (Task Analysis & Planning)
              ↓
    ┌─────────┼─────────┐
    ↓         ↓         ↓
 Planner   Executor   Research
 (Plans)   (Does)     (Finds Info)
    │         │         │
    └─────────┼─────────┘
              ↓
          Tools Registry
    ┌────────────────────┐
    │ File | Shell | Code │ Search | Browser
    └────────────────────┘
              ↓
          Task Results
```

### Available Agents

| Agent | Role | Example |
|-------|------|---------|
| **Orchestrator** | Main controller, decomposes tasks | Routes your request to specialists |
| **Planner** | Creates execution plans | Plans steps to build app |
| **Executor** | Runs commands & tools | Creates files, runs code |
| **Research** | Searches web & documents | Finds libraries, APIs |

---

## 🔧 Available Tools

### File Operations
```python
# Read file
GET /api/tools/file/read?path=/path/to/file.txt

# Write file
POST /api/tools/file/write
Body: {"path": "/file.txt", "content": "..."}

# List directory
GET /api/tools/file/list?path=/path
```

### Shell Commands
```bash
# Execute command
curl -X POST http://localhost:8000/api/tools/shell/execute \
  -d '{"command": "ls -la"}'
```

### Code Execution
```python
# Run Python code
POST /api/tools/code/python
Body: {"code": "print('Hello')"}
```

### Web Search
```bash
# Search the web
GET /api/tools/search?query=python+fastapi
```

### Browser Automation
```python
# Navigate and extract
POST /api/tools/browser/navigate
Body: {"url": "https://example.com"}
```

---

## 📊 API Documentation

### Swagger UI
Visit http://localhost:8000/docs for interactive API documentation

### Key Endpoints

**Tasks**
- `POST /api/tasks` - Create task
- `GET /api/tasks/{id}` - Get status
- `GET /api/tasks` - List all
- `POST /api/tasks/{id}/cancel` - Cancel

**Agents**
- `GET /api/agents` - List agents
- `POST /api/agents/{type}/execute` - Execute agent
- `GET /api/agents/{type}/status` - Agent status

**WebSocket**
- `WS /ws/tasks/{id}` - Real-time task updates
- `WS /ws/agents` - Real-time agent status

---

## ⚙️ Configuration

Edit `.env` to customize:

```env
# API
API_HOST=0.0.0.0          # Listen on all IPs
API_PORT=8000              # Port number

# LLM
GEMINI_API_KEY=sk_...      # Your API key
LLM_MODEL=gemini-2.5-flash # Model to use
LLM_TEMPERATURE=0.7        # Creativity (0-1)

# Security
ALLOW_SHELL_ACCESS=true    # Allow command execution
SANDBOX_MODE=false         # Run code safely

# Other
DATABASE_URL=sqlite:///./omniagent.db
LOG_LEVEL=INFO
```

---

## 🐛 Troubleshooting

### Docker issues
```bash
# Clean up
docker-compose down -v

# Rebuild
docker-compose up --build

# Check logs
docker-compose logs -f backend
```

### API connection failed
```bash
# Check API is running
curl http://localhost:8000/health

# Check GEMINI_API_KEY in .env
# Verify .env exists: cat .env
```

### Frontend won't load
```bash
# Check Node version
node --version  # Should be 18+

# Clear cache
rm -rf frontend/node_modules
npm install
```

### WebSocket not connecting
- Open DevTools (F12) → Network → WS
- Check that API is accessible
- Verify browser allows WebSocket

---

## 📚 Example Tasks

### 1. Build a Web Scraper
```
"Create a Python script that scrapes BBC News headlines 
and saves them to a CSV file"
```

### 2. Generate Code
```
"Write a TypeScript function that validates email addresses 
and returns detailed error messages"
```

### 3. Analyze Data
```
"Read the data.json file, analyze it, and create a summary 
of key statistics"
```

### 4. Browser Automation
```
"Navigate to google.com, search for 'AI', take a screenshot, 
and save it"
```

### 5. Complex Workflow
```
"Create a todo app with:
- Add task with title & description
- Mark complete/incomplete
- Delete task
- Persist to JSON file
- Run with 'npm start'"
```

---

## 🔌 Extending OmniAgent

### Add Custom Tool

1. Create in `backend/tools/custom_tool.py`:
```python
class CustomTool:
    @staticmethod
    def my_function(arg1, arg2):
        return "result"
```

2. Register in agent:
```python
agent.register_tool("custom", CustomTool.my_function)
```

### Add Custom Agent

1. Create in `backend/agents/custom.py`:
```python
from agents.base import BaseAgent

class CustomAgent(BaseAgent):
    async def execute(self, task):
        return "result"
```

2. Register in `api/main.py`:
```python
AgentFactory.register("custom", CustomAgent)
```

---

## 📞 Support

- **Issues**: Check logs in terminals
- **Docs**: http://localhost:8000/docs
- **Questions**: See README.md

---

## 🎓 Next Steps

1. ✅ Complete Quick Start (this guide)
2. 📖 Read [Concepts Guide](./docs/concepts.md)
3. 🔧 Try [Example Tasks](#example-tasks)
4. 🧬 Extend with [Custom Tools](#extending-omnagent)
5. 🚀 Deploy with [Docker](./docker-compose.yml)

---

**Happy automating! 🤖**
