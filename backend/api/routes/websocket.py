"""WebSocket routes for real-time updates."""
import logging
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from core.websocket import manager

logger = logging.getLogger(__name__)
router = APIRouter()


@router.websocket("/ws/tasks/{task_id}")
async def websocket_task_updates(websocket: WebSocket, task_id: str):
    """
    WebSocket endpoint for real-time task updates.
    
    Usage:
        ws://localhost:8000/ws/tasks/{task_id}
    """
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive and listen for messages
            data = await websocket.receive_text()
            if data == "ping":
                await manager.send_personal(websocket, {"type": "pong"})
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info(f"Task updates disconnected: {task_id}")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)


@router.websocket("/ws/agents")
async def websocket_agent_status(websocket: WebSocket):
    """
    WebSocket endpoint for agent status updates.
    
    Usage:
        ws://localhost:8000/ws/agents
    """
    await manager.connect(websocket)
    try:
        # Send initial agent status
        await manager.send_personal(websocket, {
            "type": "agents_status",
            "agents": ["orchestrator", "planner", "executor", "research"],
            "timestamp": None
        })
        
        while True:
            data = await websocket.receive_text()
            if data == "ping":
                await manager.send_personal(websocket, {"type": "pong"})
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info("Agent status disconnected")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)


@router.post("/ws/broadcast")
async def broadcast_update(message: dict):
    """
    Broadcast a message to all connected clients.
    For internal use by agents/tasks.
    """
    try:
        await manager.broadcast(message)
        return {"status": "broadcasted"}
    except Exception as e:
        logger.error(f"Broadcast error: {e}")
        raise
