from typing import Any, Dict
from modules.network_monitor import NetworkMonitor
from modules.response_engine import ResponseEngine


def build_analytics(monitor: NetworkMonitor, response: ResponseEngine) -> Dict[str, Any]:
    devices = list(monitor.devices.values())
    total = max(len(devices), 1)
    compromised = sum(1 for d in devices if d.status == "COMPROMISED" and not d.isolated)
    isolated = sum(1 for d in devices if d.isolated)
    active_threats = sum(1 for a in response.alerts if a.status in ("OPEN", "AWAITING APPROVAL"))
    critical_alerts = sum(1 for a in response.alerts if a.severity == "CRITICAL" and a.status != "RESOLVED")
    contained = sum(1 for a in response.alerts if a.status in ("CONTAINED", "RESOLVED"))
    health = max(0, round(((total - compromised * 2.2 - isolated * 0.35) / total) * 100))
    rate = 100 if not response.alerts else round((contained / len(response.alerts)) * 100)

    return {
        "total_devices": len(devices),
        "active_threats": active_threats,
        "critical_alerts": critical_alerts,
        "compromised_endpoints": compromised,
        "isolated_devices": isolated,
        "inbound_pps": sum(d.in_pps for d in devices),
        "outbound_pps": sum(d.out_pps for d in devices),
        "network_health": health,
        "containment_rate": rate,
    }
