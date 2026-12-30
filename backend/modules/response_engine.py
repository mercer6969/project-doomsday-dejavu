from typing import Dict, List, Optional
from database import Database
from models import ResponseMode, ThreatAlert
from modules.network_monitor import NetworkMonitor, now_stamp


class ResponseEngine:
    def __init__(self, monitor: NetworkMonitor, db: Database) -> None:
        self.monitor = monitor
        self.db = db
        self.mode: ResponseMode = "ASSISTED"
        self.threshold: int = 72
        self.alerts: List[ThreatAlert] = []
        self.pending_approvals: List[Dict[str, str]] = []

    def register_alert(self, alert: ThreatAlert) -> None:
        self.alerts.insert(0, alert)
        src = self.monitor.devices.get(alert.source_id)
        if src:
            src.alerts += 1
            src.recommend = alert.recommended_action
        self.db.save_alert(alert.model_dump())
        self.db.log_event(
            alert.timestamp,
            "threat",
            alert.source_id,
            f"[{alert.severity}] {alert.id}: {alert.category}",
            f"{alert.source_id} -> {alert.dest_id} | {alert.evidence} ({alert.engine})",
        )
        if alert.severity in ("CRITICAL", "HIGH"):
            if self.mode == "AUTONOMOUS" and src and src.risk >= self.threshold:
                self.isolate_device(alert.source_id, f"Autonomous policy triggered by {alert.id}", True, alert.id)
            elif self.mode == "ASSISTED":
                alert.status = "AWAITING APPROVAL"
                self.db.save_alert(alert.model_dump())
                self.pending_approvals.insert(0, {
                    "threat_id": alert.id,
                    "node_id": alert.source_id,
                    "severity": alert.severity,
                    "action": alert.recommended_action,
                    "timestamp": now_stamp(),
                })

    def isolate_device(self, node_id: str, reason: str, is_auto: bool = False, threat_id: Optional[str] = None) -> bool:
        dev = self.monitor.devices.get(node_id)
        if not dev or dev.isolated:
            return False
        dev.isolated = True
        dev.status = "ISOLATED"
        dev.in_pps = 0
        dev.out_pps = 0
        dev.recommend = "Isolated. Verify forensic state before restoring."
        self.pending_approvals = [p for p in self.pending_approvals if p["node_id"] != node_id]
        for a in self.alerts:
            if a.source_id == node_id or a.id == threat_id:
                a.status = "CONTAINED"
                self.db.save_alert(a.model_dump())
        neighbors = ", ".join(self.monitor.get_neighbors(node_id)) or "None"
        tag = "AUTONOMOUS CONTAINMENT" if is_auto else "OPERATOR ISOLATION"
        self.db.log_event(now_stamp(), "contain", node_id, f"{tag}: {node_id}", f"{reason}. Severed links: [{neighbors}].")
        return True

    def restore_device(self, node_id: str) -> bool:
        dev = self.monitor.devices.get(node_id)
        if not dev:
            return False
        dev.isolated = False
        dev.ip_restricted = False
        dev.account_disabled = False
        dev.status = "HEALTHY"
        dev.risk = 10
        dev.in_pps = 38
        dev.out_pps = 34
        dev.recommend = "Verified clean. Continue monitoring."
        for a in self.alerts:
            if a.source_id == node_id and a.status != "RESOLVED":
                a.status = "RESOLVED"
                self.db.save_alert(a.model_dump())
        self.pending_approvals = [p for p in self.pending_approvals if p["node_id"] != node_id]
        self.db.log_event(now_stamp(), "rollback", node_id, f"VERIFIED RESTORE: {node_id}", "Device returned to normal service.")
        return True
