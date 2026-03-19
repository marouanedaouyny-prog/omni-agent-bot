# OmniAgent - Multi-Agent AI Automation System

A powerful multi-agent AI system powered by Google Gemini 2.5 Flash, designed to automate complex workflows using specialized agents and a comprehensive tool registry.

## 🎯 Overview

OmniAgent is a production-ready framework for building AI-powered automation systems with:

- **Multi-Agent Architecture**: Specialized agents (Orchestrator, Planner, Executor, Research)
- **Tool Registry**: File operations, shell commands, browser automation, web search, code execution
- **FastAPI Backend**: High-performance async API with WebSocket support
- **React Frontend**: Modern, responsive web interface
- **Docker Ready**: One-command deployment with Docker Compose

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    OmniAgent System                              │
│                                                                   │
│  Frontend (React+Vite) ←→ API Layer (FastAPI) ←→ Orchestrator   │
│                                    │                              │
│           ┌───────────────────────┼───────────────────────┐     │
│           ▼                       ▼                       ▼      │
│      Planner Agent          Executor Agent          Research     │
│      (Plan Creation)        (Task Execution)        (Information) │
│                                    │                              │
│           ┌───────────────────────┴───────────────────────┐     │
│           ▼                                                ▼      │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │              🔧 Tool Registry                              │ │
│  │  File Ops │ Shell │ Browser │ Search │ Code │ Memory     │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose (recommended)
- Python 3.11+ (for local development)
- Node.js 18+ (for local frontend development)
- Google Gemini API Key

### 1. Set up environment

```bash
# Copy .env template and add your Gemini API key
cp .env.example .env
# Edit .env and add GEMINI_API_KEY
```

### 2. Run with Docker Compose

```bash
docker-compose up --build
```

This starts:
- **Backend API**: http://localhost:8000
- **Frontend UI**: http://localhost:5173
- **API Docs**: http://localhost:8000/docs

### 3. Local Development

#### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn api.main:app --reload
```

#### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## 📡 API Endpoints

### Tasks
- `POST /api/tasks` - Create task
- `GET /api/tasks/{id}` - Get task
- `GET /api/tasks` - List tasks
- `POST /api/tasks/{id}/cancel` - Cancel task

### Agents
- `GET /api/agents` - List available agents
- `POST /api/agents/{type}/execute` - Execute agent
- `GET /api/agents/{type}/status` - Agent status

### System
- `GET /` - Health check
- `GET /docs` - Swagger documentation

## 🤖 Available Agents

1. **Orchestrator** - Task decomposition and delegation
2. **Planner** - Execution planning and analysis
3. **Executor** - Task execution using tools
4. **Research** - Information gathering

## 🔧 Available Tools

- **File Operations**: read, write, list, create, delete
- **Shell Commands**: execute, install packages
- **Browser Automation**: navigate, click, fill forms, extract content
- **Web Search**: DuckDuckGo integration
- **Code Execution**: Python, JavaScript
- **Memory**: Context storage and retrieval

## 📦 Project Structure

```
omniagent/
├── backend/
│   ├── agents/           # Agent implementations
│   ├── tools/            # Tool implementations
│   ├── core/             # Core utilities
│   ├── api/              # FastAPI application
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── hooks/        # Custom hooks
│   │   ├── pages/        # Page components
│   │   └── App.tsx
│   ├── package.json
│   ├── vite.config.ts
│   └── Dockerfile
│
├── docker-compose.yml
├── .env
└── README.md
```

## 🔐 Security Considerations

- API runs on localhost by default
- Shell access is unrestricted in dev mode
- Set `SANDBOX_MODE=true` for untrusted code execution
- Use environment variables for sensitive data
- Enable HTTPS in production

## 🛠️ Configuration

All settings are in `.env`:

```env
# API
API_HOST=0.0.0.0
API_PORT=8000

# LLM
GEMINI_API_KEY=your_key_here
LLM_MODEL=gemini-2.5-flash
LLM_TEMPERATURE=0.7

# Security
SANDBOX_MODE=false
ALLOW_SHELL_ACCESS=true
```

## 📊 Development Status

- ✅ Phase 1: Core Infrastructure
- ✅ Phase 2: Tools Implementation
- ✅ Phase 3: Agent Implementation
- ✅ Phase 4: API & Frontend
- 🔄 Phase 5: Testing & Polish

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## 📝 License

MIT License - See LICENSE file for details

## 🆘 Troubleshooting

### Backend won't start
- Check GEMINI_API_KEY is set in .env
- Verify Python 3.11+ is installed
- Check port 8000 is available

### Frontend can't connect to API
- Verify backend is running on :8000
- Check CORS settings in api/main.py
- Verify proxy settings in vite.config.ts

### Docker issues
- Run `docker-compose down` to clean up
- Delete dangling containers: `docker system prune`
- Rebuild: `docker-compose up --build`

## 🔗 Links

- [Gemini API Docs](https://ai.google.dev/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Docker Documentation](https://docs.docker.com/)

---

**Built with ❤️ using Gemini 2.5 Flash**
