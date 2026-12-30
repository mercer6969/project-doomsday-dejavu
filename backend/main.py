import asyncio
import os
from typing import Any, Dict
from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from database import Database
from models import AIQueryRequest, AttackRequest, ModeUpdateRequest, ThresholdUpdateRequest
from modules.analytics import build_analytics
from modules.doom_ai import DoomIntelligenceCore
from modules.network_monitor import NetworkMonitor
from modules.response_engine import ResponseEngine
from modules.threat_detector import ThreatDetector
from modules.threat_intel import ThreatIntelligence

app = FastAPI(
    title="PROJECT DOOMSDAY · Team DejaVu",
    description="Doom's Network Defence System — Real-Time Visualisation, AI Threat Detection & Automated Response",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

db = Database()
monitor = NetworkMonitor()
detector = ThreatDetector()
intel = ThreatIntelligence()
response_engine = ResponseEngine(monitor, db)
doom_ai = DoomIntelligenceCore(monitor, response_engine)


def get_snapshot() -> Dict[str, Any]:
    return {
        "team": "DejaVu",
        "mode": response_engine.mode,
        "threshold": response_engine.threshold,
        "kpis": build_analytics(monitor, response_engine),
        "devices": [d.model_dump() for d in monitor.devices.values()],
        "edges": monitor.edges,
        "alerts": [a.model_dump() for a in response_engine.alerts[:40]],
        "pending_approvals": response_engine.pending_approvals,
        "audit_logs": db.get_recent_logs(60),
    }


@app.get("/")
def serve_ui():
    preview = os.path.join(os.path.dirname(__file__), "..", "frontend", "standalone_preview.html")
    if os.path.exists(preview):
        return FileResponse(preview)
    return {"status": "PROJECT DOOMSDAY API running", "team": "DejaVu", "docs": "/docs"}


@app.get("/api/state")
def api_state():
    return get_snapshot()


@app.post("/api/mode")
def api_set_mode(req: ModeUpdateRequest):
    response_engine.mode = req.mode
    return {"mode": response_engine.mode}


@app.post("/api/threshold")
def api_set_threshold(req: ThresholdUpdateRequest):
    response_engine.threshold = max(45, min(95, req.threshold))
    return {"threshold": response_engine.threshold}


@app.post("/api/simulate/attack")
def api_simulate_attack(req: AttackRequest):
    atk = req.attack_type
    if atk == "portscan":
        dev = monitor.devices["EXT-NET"]
        dev.risk, dev.out_pps, dev.status = 68, 260, "SUSPICIOUS"
        alert = detector.create_alert("Port Scanning", "MEDIUM", "EXT-NET", "GW-01", "Sequential SYN sweep across 128 TCP ports.", "Heuristic Rule Engine", 92, "Restrict simulated IP 198.51.100.4.")
    elif atk == "ddos":
        dev = monitor.devices["WEB-01"]
        dev.risk, dev.in_pps, dev.out_pps, dev.status = 91, 920, 410, "COMPROMISED"
        alert = detector.create_alert("Denial-of-Service Indicator", "CRITICAL", "WEB-01", "API-01", f"Traffic surge 14x baseline (ML score {detector.ml_anomaly_score(dev)}).", "ML Anomaly (IsolationForest)", 94, "Isolate WEB-01 immediately.")
    elif atk == "bruteforce":
        dev = monitor.devices["AUTH-01"]
        dev.risk, dev.in_pps, dev.status = 84, 340, "COMPROMISED"
        alert = detector.create_alert("Brute-Force Login Attempt", "HIGH", "AUTH-01", "DB-01", "64 consecutive failed logins on privileged account.", "Heuristic Rule Engine", 96, "Disable account and quarantine AUTH-01.")
    elif atk == "exfil":
        dev = monitor.devices["DB-01"]
        dev.risk, dev.out_pps, dev.status = 93, 780, "COMPROMISED"
        alert = detector.create_alert("Potential Data Exfiltration", "CRITICAL", "DB-01", "CLOUD-EDGE", "Unusual encrypted outbound burst (780 pps).", "ML Anomaly (IsolationForest)", 91, "Isolate DB-01 and sever outbound relay.")
    elif atk == "worm":
        dev = monitor.devices["WS-02"]
        dev.risk, dev.out_pps, dev.status = 89, 390, "COMPROMISED"
        alert = detector.create_alert("Lateral Movement Indicator", "CRITICAL", "WS-02", "AUTH-01", "East-west SMB probing propagating from WS-02.", "ML Anomaly (IsolationForest)", 93, "Quarantine WS-02 immediately.")
    else:
        rogue = monitor.spawn_rogue()
        rogue.status, rogue.risk = "COMPROMISED", 88
        alert = detector.create_alert("Unauthorised Device", "CRITICAL", "ROGUE-99", "WEB-01", "Unknown MAC DE:AD:BE:EF:99:01 joined perimeter.", "Simulated Threat Event", 98, "Isolate ROGUE-99 immediately.")

    response_engine.register_alert(alert)
    return {"alert": alert.model_dump(), "correlation": intel.correlate(alert, monitor)}


@app.post("/api/devices/{node_id}/isolate")
def api_isolate(node_id: str):
    if not response_engine.isolate_device(node_id, "API operator isolation", False):
        raise HTTPException(status_code=404, detail="Device not found or already isolated")
    return {"status": "isolated", "node_id": node_id}


@app.post("/api/devices/{node_id}/restore")
def api_restore(node_id: str):
    if not response_engine.restore_device(node_id):
        raise HTTPException(status_code=404, detail="Device not found")
    return {"status": "restored", "node_id": node_id}


@app.post("/api/ai/query")
def api_ai_query(req: AIQueryRequest):
    return {"reply": doom_ai.handle_query(req.query)}


@app.post("/api/reset")
def api_reset():
    monitor.reset()
    response_engine.alerts.clear()
    response_engine.pending_approvals.clear()
    db.clear_all()
    return {"status": "reset"}


@app.websocket("/ws/telemetry")
async def ws_telemetry(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            monitor.tick()
            await ws.send_json(get_snapshot())
            await asyncio.sleep(1.0)
    except WebSocketDisconnect:
        pass
