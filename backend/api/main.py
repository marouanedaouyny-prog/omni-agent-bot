"""FastAPI main application with global TaskQueue."""
import logging
import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import routers
from api.routes.tasks import router as tasks_router, set_task_queue
from api.routes import router as agents_router
from api.routes.websocket import router as websocket_router
from core import init_gemini, AgentFactory, TaskQueue
from agents import OrchestratorAgent, PlannerAgent, ExecutorAgent, ResearchAgent

# Global task queue
global_task_queue = TaskQueue(max_workers=2)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    # Startup
    try:
        logger.info("🚀 Starting OmniAgent...")
        init_gemini()

        # Register agents
        AgentFactory.register("orchestrator", OrchestratorAgent)
        AgentFactory.register("planner", PlannerAgent)
        AgentFactory.register("executor", ExecutorAgent)
        AgentFactory.register("research", ResearchAgent)

        # Set task queue in routes (workers not needed - tasks execute immediately)
        set_task_queue(global_task_queue)

        # Auto-generate agents for frequent tasks
        try:
            from core.agent_suggester import AgentSuggester
            suggester = AgentSuggester()
            generated = suggester.suggest_and_generate_agents()
            logger.info(f"✓ Auto-generated agents for frequent tasks: {generated}")
        except Exception as e:
            logger.warning(f"AgentSuggester error: {e}")

        logger.info("✓ OmniAgent ready!")
    except Exception as e:
        logger.error(f"Startup error: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down OmniAgent...")


# Create FastAPI app
app = FastAPI(
    title="OmniAgent API",
    description="Multi-Agent AI Automation System",
    version="0.1.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(tasks_router)
app.include_router(agents_router)
app.include_router(websocket_router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "OmniAgent",
        "version": "0.1.0",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    from core import settings
    
    uvicorn.run(
        "api.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True
    )
