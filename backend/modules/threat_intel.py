from typing import Any, Dict, List
from models import ThreatAlert
from modules.network_monitor import NetworkMonitor


class ThreatIntelligence:
    def correlate(self, alert: ThreatAlert, monitor: NetworkMonitor) -> Dict[str, Any]:
        neighbors = monitor.get_neighbors(alert.source_id)
        return {
            "threat_id": alert.id,
            "summary": f"{alert.category} ({alert.severity}) originated on {alert.source_id} targeting {alert.dest_id}.",
            "detection_engine": alert.engine,
            "confidence": alert.confidence,
            "potentially_affected": neighbors,
            "recommended_action": alert.recommended_action,
        }
