from typing import List, Literal, Optional
from pydantic import BaseModel

DeviceStatus = Literal["HEALTHY", "SUSPICIOUS", "COMPROMISED", "ISOLATED", "DISCONNECTED"]
SeverityLevel = Literal["CRITICAL", "HIGH", "MEDIUM", "LOW"]
ResponseMode = Literal["MANUAL", "ASSISTED", "AUTONOMOUS"]
DetectionEngine = Literal[
    "ML Anomaly (IsolationForest)",
    "Heuristic Rule Engine",
    "Simulated Threat Event",
]


class Device(BaseModel):
    id: str
    label: str
    ip: str
    mac: str
    type: str
    rx: float
    ry: float
    status: DeviceStatus = "HEALTHY"
    risk: int = 10
    in_pps: int = 35
    out_pps: int = 30
    alerts: int = 0
    last_seen: str = ""
    ip_restricted: bool = False
    account_disabled: bool = False
    isolated: bool = False
    recommend: str = "Continue passive telemetry observation."


class ThreatAlert(BaseModel):
    id: str
    category: str
    severity: SeverityLevel
    source_id: str
    dest_id: str
    timestamp: str
    evidence: str
    engine: DetectionEngine
    confidence: int
    recommended_action: str
    status: Literal["OPEN", "AWAITING APPROVAL", "CONTAINED", "RESOLVED"] = "OPEN"


class AuditEvent(BaseModel):
    timestamp: str
    category: str
    node_id: str
    title: str
    detail: str


class ModeUpdateRequest(BaseModel):
    mode: ResponseMode


class ThresholdUpdateRequest(BaseModel):
    threshold: int


class AttackRequest(BaseModel):
    attack_type: Literal["portscan", "ddos", "bruteforce", "exfil", "worm", "rogue"]


class AIQueryRequest(BaseModel):
    query: str
