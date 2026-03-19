"""Task queue management with background workers."""
import asyncio
import uuid
import logging
from typing import Optional, Callable
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

from .agent_factory import AgentFactory

logger = logging.getLogger(__name__)


class TaskStatus(str, Enum):
    """Task status enumeration."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    """Task data model."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    description: str = ""
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = field(default_factory=datetime.utcnow)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    result: Optional[str] = None
    error: Optional[str] = None
    priority: int = 0


class TaskQueue:
    """Async task queue manager with simple worker processing.

    Workers will create an `Orchestrator` and `Executor` agent via
    `AgentFactory` to analyze and execute tasks. This is a lightweight
    implementation for local development/testing.
    """

    def __init__(self, max_workers: int = 2):
        import sqlite3
        self.queue: asyncio.Queue = asyncio.Queue()
        self.tasks: dict = {}
        self.max_workers = max_workers
        self.workers_running = False
        self._worker_tasks = []
        self.db_path = 'omniagent.db'
        self._init_db()

    def _init_db(self):
        import sqlite3
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS tasks (
            id TEXT PRIMARY KEY,
            description TEXT,
            status TEXT,
            created_at TEXT,
            started_at TEXT,
            completed_at TEXT,
            result TEXT,
            error TEXT,
            priority INTEGER
        )''')
        conn.commit()
        conn.close()

    def _save_task(self, task):
        import sqlite3
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''REPLACE INTO tasks (id, description, status, created_at, started_at, completed_at, result, error, priority) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''', (
            task.id,
            task.description,
            str(task.status),
            str(task.created_at),
            str(task.started_at) if task.started_at else None,
            str(task.completed_at) if task.completed_at else None,
            task.result,
            task.error,
            task.priority
        ))
        conn.commit()
        conn.close()

    async def add_task(self, description: str, priority: int = 0) -> str:
        """Add task to queue and process immediately in background."""
        task = Task(description=description, priority=priority)
        self.tasks[task.id] = task
        self._save_task(task)
        logger.info(f"✓ Task added: {task.id}")

        # Process the task immediately in the background (don't await)
        asyncio.create_task(self._process_task_async(task))

        return task.id
    
    async def _process_task_async(self, task: Task):
        """Process a single task asynchronously (not awaited by caller)."""
        import traceback
        try:
            if task.status == TaskStatus.CANCELLED:
                logger.info(f"Skipping cancelled task {task.id}")
                return

            task.status = TaskStatus.RUNNING
            task.started_at = datetime.utcnow()
            logger.info(f"Processing task {task.id}: {task.description}")
            self._save_task(task)

            # Orchestrate
            try:
                orchestrator = AgentFactory.create('orchestrator')
                plan = await orchestrator.execute(task.description)
                logger.info(f"Task {task.id} orchestrator plan: {plan[:100] if plan else 'empty'}")
            except Exception as e:
                logger.error(f"Orchestrator failed for {task.id}: {e}")
                logger.error(traceback.format_exc())
                task.status = TaskStatus.FAILED
                task.error = str(e)
                task.completed_at = datetime.utcnow()
                self._save_task(task)
                return

            # Execute
            try:
                executor = AgentFactory.create('executor')
                result = await executor.execute(plan or task.description)
                task.result = str(result)
                task.status = TaskStatus.COMPLETED
                task.completed_at = datetime.utcnow()
                logger.info(f"Task {task.id} completed: {str(result)[:100]}")
                self._save_task(task)
            except Exception as e:
                logger.error(f"Executor failed for {task.id}: {e}")
                logger.error(traceback.format_exc())
                task.status = TaskStatus.FAILED
                task.error = str(e)
                task.completed_at = datetime.utcnow()
                self._save_task(task)

        except Exception as e:
            logger.error(f"Unexpected error processing task {task.id}: {e}")
            logger.error(traceback.format_exc())
            task.status = TaskStatus.FAILED
            task.error = str(e)
            task.completed_at = datetime.utcnow()
            self._save_task(task)

    async def get_task(self, task_id: str) -> Optional[Task]:
        """Get task by ID."""
        return self.tasks.get(task_id)

    async def list_tasks(self) -> list:
        """List all tasks."""
        return list(self.tasks.values())

    async def cancel_task(self, task_id: str) -> bool:
        """Cancel a task."""
        if task_id in self.tasks:
            task = self.tasks[task_id]
            if task.status == TaskStatus.PENDING:
                task.status = TaskStatus.CANCELLED
                return True
        return False

    async def _start_workers(self):
        """Spawn background worker coroutines."""
        if self.workers_running:
            return
        self.workers_running = True
        loop = asyncio.get_running_loop()
        for i in range(self.max_workers):
            wt = loop.create_task(self._worker_loop(i))
            self._worker_tasks.append(wt)
        logger.info(f"✓ Started {len(self._worker_tasks)} task workers")

    async def _worker_loop(self, worker_id: int):
        """Continuously process tasks from the queue."""
        logger.info(f"Worker {worker_id} started")
        while True:
            task: Task = await self.queue.get()
            try:
                if task.status == TaskStatus.CANCELLED:
                    logger.info(f"Skipping cancelled task {task.id}")
                    continue

                task.status = TaskStatus.RUNNING
                task.started_at = datetime.utcnow()
                logger.info(f"Worker {worker_id} running task {task.id}: {task.description}")

                # Orchestrate then execute - simple flow
                try:
                    orchestrator = AgentFactory.create('orchestrator')
                    plan = await orchestrator.execute(task.description)
                except Exception as e:
                    logger.error(f"Orchestrator failed for {task.id}: {e}")
                    task.status = TaskStatus.FAILED
                    task.error = str(e)
                    continue

                try:
                    executor = AgentFactory.create('executor')
                    # For now send the original description or plan to executor
                    result = await executor.execute(plan or task.description)
                    task.result = str(result)
                    task.status = TaskStatus.COMPLETED
                    task.completed_at = datetime.utcnow()
                    logger.info(f"Task {task.id} completed")
                except Exception as e:
                    logger.error(f"Executor failed for {task.id}: {e}")
                    task.status = TaskStatus.FAILED
                    task.error = str(e)

            finally:
                try:
                    self.queue.task_done()
                except Exception:
                    pass
