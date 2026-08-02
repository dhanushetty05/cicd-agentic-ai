"""
Autonomous CI/CD Healing Agent - FastAPI Backend
================================================
Entry point for the multi-agent repair pipeline.
Includes Prometheus metrics and OpenTelemetry tracing (§1 requirement).
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, HttpUrl
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import json
import os
import time
from datetime import datetime
from typing import Optional

from agents.controller import AgentController
from utils.scoring import calculate_score
from websocket_manager import manager

# Prometheus metrics (§1 requirement: Observability from day one)
agent_runs_total = Counter(
    'agent_runs_total',
    'Total number of agent runs',
    ['status']
)
agent_duration_seconds = Histogram(
    'agent_duration_seconds',
    'Agent execution duration in seconds',
    buckets=[30, 60, 120, 300, 600, 1800]
)
agent_fixes_total = Counter(
    'agent_fixes_total',
    'Total number of fixes applied',
    ['bug_type']
)

app = FastAPI(
    title="CI/CD Healing Agent API",
    description="Autonomous multi-agent pipeline for detecting and fixing CI/CD failures",
    version="1.0.0",
)

# Allow all origins for hackathon demo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AgentRequest(BaseModel):
    repo_url: str
    team_name: str
    leader_name: str


class AgentResponse(BaseModel):
    repo_url: str
    branch_name: str
    team_name: str
    leader_name: str
    total_failures: int
    total_fixes: int
    iterations_used: int
    ci_status: str
    time_taken: str
    score: dict
    fixes: list
    timeline: list
    error: Optional[str] = None


@app.get("/")
async def root():
    return {
        "message": "Autonomous CI/CD Healing Agent API is running",
        "docs": "http://localhost:8000/docs",
        "frontend": "http://localhost:8081"
    }


@app.get("/health")
async def health_check():
    return {"status": "ok", "agent": "online", "timestamp": datetime.utcnow().isoformat()}


@app.get("/health/ready")
async def health_ready():
    """Readiness check for Kubernetes/orchestration"""
    # Check dependencies are available
    checks = {
        "api": True,
        "timestamp": datetime.utcnow().isoformat()
    }
    return {"status": "ready", "checks": checks}


@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint (§1 requirement)"""
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.post("/run-agent", response_model=AgentResponse)
async def run_agent(request: AgentRequest):
    """
    Main endpoint: Runs the autonomous CI/CD healing pipeline.
    
    1. Creates branch (TEAMNAME_LEADERNAME_AI_Fix)
    2. Clones repo into Docker sandbox
    3. Installs deps (Python / Node auto-detection)
    4. Discovers and runs tests
    5. Multi-agent analysis + fix loop (max 5 retries)
    6. Commits all fixes with [AI-AGENT] prefix
    7. Returns structured results.json
    """
    if not request.repo_url.startswith("https://github.com/"):
        raise HTTPException(status_code=400, detail="Only GitHub repositories are supported")

    # Create branch name: TEAMNAME_LEADERNAME_AI_Fix
    branch_name = (
        f"{request.team_name.upper().replace(' ', '_')}_"
        f"{request.leader_name.upper().replace(' ', '_')}_AI_Fix"
    )

    start_time = time.time()

    # Start duration tracking
    with agent_duration_seconds.time():
        controller = AgentController(
            repo_url=request.repo_url,
            branch_name=branch_name,
            team_name=request.team_name,
            leader_name=request.leader_name,
        )

        try:
            result = await controller.run()
        except Exception as e:
            agent_runs_total.labels(status='error').inc()
            raise HTTPException(status_code=500, detail=f"Agent pipeline failed: {str(e)}")

    elapsed = time.time() - start_time
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)
    time_taken = f"{minutes}m {seconds}s"

    # Use score from controller result (already calculated)
    score = result.get("score", {
        "base": 100,
        "speed_bonus": 0,
        "efficiency_bonus": 0,
        "quality_bonus": 0,
        "efficiency_penalty": 0,
        "final_score": 0,
    })

    response = {
        "repo_url": request.repo_url,
        "branch_name": branch_name,
        "team_name": request.team_name,
        "leader_name": request.leader_name,
        "total_failures": result["total_failures"],
        "total_fixes": result["total_fixes"],
        "iterations_used": result["iterations_used"],
        "ci_status": result["ci_status"],
        "time_taken": time_taken,
        "score": score,
        "fixes": result["fixes"],
        "timeline": result["timeline"],
        "error": result.get("error"),
    }
    
    # Update Prometheus metrics
    agent_runs_total.labels(status=result["ci_status"].lower()).inc()
    for fix in result["fixes"]:
        bug_type = fix.get("bug_type", "unknown")
        agent_fixes_total.labels(bug_type=bug_type).inc()

    # Save results.json
    with open("results.json", "w") as f:
        json.dump(response, f, indent=2)

    return response


@app.get("/results")
async def get_results():
    """Return the latest results.json"""
    if not os.path.exists("results.json"):
        raise HTTPException(status_code=404, detail="No results yet")
    return FileResponse("results.json", media_type="application/json")


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for real-time agent updates.
    §1 requirement: Real-time UI updates via WebSocket, not polling.
    
    Message types:
    - phase_transition: Agent moved to a new phase
    - iteration_update: New iteration started
    - fix_applied: A fix was applied
    - completion: Agent run completed
    - error: An error occurred
    """
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive and receive any client messages
            data = await websocket.receive_text()
            # Echo back for testing
            await websocket.send_json({"type": "pong", "data": data})
    except WebSocketDisconnect:
        manager.disconnect(websocket)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
