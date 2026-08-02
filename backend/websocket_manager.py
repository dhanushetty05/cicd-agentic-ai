"""
WebSocket Manager for Real-Time Updates
========================================
Implements §1 requirement: Real-time UI updates via WebSocket, not polling.
"""

from fastapi import WebSocket, WebSocketDisconnect
from typing import List, Dict
import json
import asyncio
import logging

logger = logging.getLogger(__name__)


class ConnectionManager:
    """Manages WebSocket connections for real-time agent updates."""
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.agent_states: Dict[str, dict] = {}
    
    async def connect(self, websocket: WebSocket):
        """Accept a new WebSocket connection."""
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"WebSocket connected. Total connections: {len(self.active_connections)}")
    
    def disconnect(self, websocket: WebSocket):
        """Remove a WebSocket connection."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        logger.info(f"WebSocket disconnected. Total connections: {len(self.active_connections)}")
    
    async def broadcast(self, message: dict):
        """Broadcast a message to all connected clients."""
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Error sending to client: {e}")
                disconnected.append(connection)
        
        # Clean up disconnected clients
        for conn in disconnected:
            self.disconnect(conn)
    
    async def send_personal(self, message: dict, websocket: WebSocket):
        """Send a message to a specific client."""
        try:
            await websocket.send_json(message)
        except Exception as e:
            logger.error(f"Error sending personal message: {e}")
            self.disconnect(websocket)
    
    async def emit_phase_transition(self, phase: str, data: dict):
        """
        Emit a phase transition event to all clients.
        This is called by the agent controller during execution.
        """
        message = {
            "type": "phase_transition",
            "phase": phase,
            "timestamp": data.get("timestamp"),
            "data": data
        }
        await self.broadcast(message)
        logger.info(f"Emitted phase transition: {phase}")
    
    async def emit_iteration_update(self, iteration: int, data: dict):
        """Emit an iteration update event."""
        message = {
            "type": "iteration_update",
            "iteration": iteration,
            "timestamp": data.get("timestamp"),
            "data": data
        }
        await self.broadcast(message)
        logger.info(f"Emitted iteration update: {iteration}")
    
    async def emit_fix_applied(self, fix: dict):
        """Emit a fix applied event."""
        message = {
            "type": "fix_applied",
            "fix": fix,
            "timestamp": fix.get("timestamp")
        }
        await self.broadcast(message)
        logger.info(f"Emitted fix applied: {fix.get('file')}")
    
    async def emit_completion(self, result: dict):
        """Emit a completion event with final results."""
        message = {
            "type": "completion",
            "result": result,
            "timestamp": result.get("timestamp")
        }
        await self.broadcast(message)
        logger.info("Emitted completion event")
    
    async def emit_error(self, error: str):
        """Emit an error event."""
        message = {
            "type": "error",
            "error": error,
            "timestamp": None  # Will be set by client
        }
        await self.broadcast(message)
        logger.error(f"Emitted error: {error}")


# Global connection manager instance
manager = ConnectionManager()
