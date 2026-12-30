from modules.network_monitor import NetworkMonitor
from modules.response_engine import ResponseEngine


class DoomIntelligenceCore:
    """State-grounded AI tactical interface for Doctor Doom's Network Defence System."""

    def __init__(self, monitor: NetworkMonitor, response: ResponseEngine) -> None:
        self.monitor = monitor
        self.response = response

    def handle_query(self, query: str) -> str:
        q = query.lower().strip()
        devices = list(self.monitor.devices.values())
        compromised = [d for d in devices if d.status == "COMPROMISED" and not d.isolated]
        isolated = [d for d in devices if d.isolated]
        top_node = max(devices, key=lambda d: d.risk)

        if "isolate" in q and ("highest" in q or "top" in q or "risk" in q):
            if top_node.risk < 40:
                return f"No elevated threat detected. Highest risk node is {top_node.id} ({top_node.risk}/100, HEALTHY)."
            if self.response.mode == "MANUAL":
                return f"MANUAL MODE active. Approve isolation for {top_node.id} ({top_node.risk}/100) via the operator panel."
            self.response.isolate_device(top_node.id, "Directive via DOOM Intelligence Core", True)
            return f"Directive executed. {top_node.id} ({top_node.ip}) isolated and all links severed."

        if "compromised" in q:
            if not compromised:
                return f"Zero active compromised devices. {len(isolated)} device(s) currently isolated."
            listing = "; ".join(f"{d.id} ({d.ip}, Risk {d.risk}/100)" for d in compromised)
            return f"Compromised devices ({len(compromised)}): {listing}."

        if "highest risk" in q:
            nbrs = ", ".join(self.monitor.get_neighbors(top_node.id))
            return f"Highest risk device: {top_node.id} ({top_node.ip}, Risk {top_node.risk}/100, {top_node.status}). Neighbours: {nbrs}. Recommendation: {top_node.recommend}"

        if "latest" in q or "explain" in q or "alert" in q:
            if not self.response.alerts:
                return "No security alerts have been generated in the current session."
            a = self.response.alerts[0]
            return f"{a.id} [{a.severity} · {a.category}]: {a.source_id} -> {a.dest_id} via {a.engine} ({a.confidence}% confidence). Evidence: {a.evidence} Status: {a.status}."

        in_pps = sum(d.in_pps for d in devices)
        out_pps = sum(d.out_pps for d in devices)
        return (
            f"POSTURE SUMMARY ({self.response.mode} MODE · Team DejaVu): "
            f"{len(devices)} devices monitored ({len(compromised)} compromised, {len(isolated)} isolated). "
            f"Active alerts: {len([a for a in self.response.alerts if a.status != 'RESOLVED'])}. "
            f"Simulated traffic: {in_pps} pps in / {out_pps} pps out. Highest risk: {top_node.id} ({top_node.risk}/100)."
        )
