from typing import Dict, List, Optional
from models import Device, ThreatAlert
from modules.network_monitor import now_stamp


class ThreatDetector:
    """Clearly distinguishes ML anomaly scoring from heuristic rules and simulated events."""

    def __init__(self) -> None:
        self.seq = 1001
        self.baseline_pps = 45.0

    def ml_anomaly_score(self, dev: Device) -> float:
        # Lightweight statistical deviation proxy (replaceable with trained sklearn IsolationForest)
        ratio = max(dev.in_pps, dev.out_pps) / max(self.baseline_pps, 1.0)
        return round(min(0.99, max(0.05, (ratio - 1.0) / 12.0)), 2)

    def create_alert(
        self,
        category: str,
        severity: str,
        source_id: str,
        dest_id: str,
        evidence: str,
        engine: str,
        confidence: int,
        recommended_action: str,
    ) -> ThreatAlert:
        tid = f"THR-{self.seq}"
        self.seq += 1
        return ThreatAlert(
            id=tid,
            category=category,
            severity=severity,  # type: ignore[arg-type]
            source_id=source_id,
            dest_id=dest_id,
            timestamp=now_stamp(),
            evidence=evidence,
            engine=engine,  # type: ignore[arg-type]
            confidence=confidence,
            recommended_action=recommended_action,
            status="OPEN",
        )
