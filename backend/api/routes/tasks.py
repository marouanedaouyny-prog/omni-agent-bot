"""Task-related API routes."""
import logging
from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from core.task_queue import Task, TaskStatus

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/tasks", tags=["tasks"])

# Global task queue set at startup by main.py
task_queue = None


def set_task_queue(queue):
    """Set the global task queue (called at app startup)."""
    global task_queue
    task_queue = queue
    logger.info(f"Task queue set: {queue}")


class TaskRequest(BaseModel):
    """Task creation request."""
    description: str
    priority: int = 0


class TaskResponse(BaseModel):
    """Task response."""
    id: str
    description: str
    status: TaskStatus
    result: str = None


@router.post("")
async def create_task(request: TaskRequest):
    """Create a new task and return a JSON-serializable dict."""
    try:
        if not task_queue:
            raise RuntimeError("Task queue not initialized")
        task_id = await task_queue.add_task(request.description, request.priority)
        task = await task_queue.get_task(task_id)
        return {
            "id": task.id,
            "description": task.description,
            "status": task.status.value if hasattr(task.status, 'value') else str(task.status),
            "result": task.result,
        }
    except Exception as e:
        logger.error(f"Error creating task: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{task_id}")
async def get_task(task_id: str):
    """Get task by ID and return JSON-serializable dict."""
    try:
        if not task_queue:
            raise RuntimeError("Task queue not initialized")
        task = await task_queue.get_task(task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return {
            "id": task.id,
            "description": task.description,
            "status": task.status.value if hasattr(task.status, 'value') else str(task.status),
            "result": task.result,
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting task: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("")
async def list_tasks():
    """List all tasks and return JSON-serializable list."""
    try:
        if not task_queue:
            raise RuntimeError("Task queue not initialized")
        tasks = await task_queue.list_tasks()
        return [
            {
                "id": t.id,
                "description": t.description,
                "status": t.status.value if hasattr(t.status, 'value') else str(t.status),
                "result": t.result,
            }
            for t in tasks
        ]
    except Exception as e:
        logger.error(f"Error listing tasks: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{task_id}/cancel")
async def cancel_task(task_id: str):
    """Cancel a task."""
    try:
        if not task_queue:
            raise RuntimeError("Task queue not initialized")
        success = await task_queue.cancel_task(task_id)
        if not success:
            raise HTTPException(status_code=400, detail="Cannot cancel task")
        return {"status": "cancelled"}
    except Exception as e:
        logger.error(f"Error cancelling task: {e}")
        raise HTTPException(status_code=500, detail=str(e))
