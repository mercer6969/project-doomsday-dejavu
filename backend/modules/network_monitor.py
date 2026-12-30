import random
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from models import Device

BASE_NODES = [
    ("EXT-NET", "External Uplink", "198.51.100.4", "FF:00:A1:12:00:01", "External", 0.08, 0.50),
    ("GW-01", "Perimeter GW", "10.42.0.1", "00:1A:2B:44:01:01", "Gateway", 0.21, 0.50),
    ("FW-02", "Arcane Firewall", "10.42.0.2", "00:1A:2B:44:01:02", "Gateway", 0.34, 0.50),
    ("DOOM-CMD-01", "Command Core", "10.42.0.10", "00:1A:2B:44:9C:01", "Command", 0.51, 0.50),
    ("WEB-01", "Web Cluster A", "10.42.1.10", "00:1A:2B:44:10:01", "Server", 0.44, 0.20),
    ("CLOUD-EDGE", "Cloud Mesh", "10.42.9.8", "00:1A:2B:44:90:08", "Cloud", 0.68, 0.18),
    ("API-01", "Core API", "10.42.2.14", "00:1A:2B:44:20:14", "Server", 0.67, 0.42),
    ("AUTH-01", "Identity Vault", "10.42.2.20", "00:1A:2B:44:20:20", "Server", 0.67, 0.72),
    ("DB-01", "Primary SQL DB", "10.42.3.5", "00:1A:2B:44:30:05", "Server", 0.87, 0.28),
    ("ML-01", "Detection ML", "10.42.3.9", "00:1A:2B:44:30:09", "Server", 0.87, 0.55),
    ("WS-01", "Operator WS-1", "10.42.4.18", "00:1A:2B:44:40:18", "Endpoint", 0.87, 0.82),
    ("WS-02", "Operator WS-2", "10.42.4.19", "00:1A:2B:44:40:19", "Endpoint", 0.34, 0.82),
]

BASE_EDGES: List[Tuple[str, str]] = [
    ("EXT-NET", "GW-01"), ("GW-01", "FW-02"), ("FW-02", "DOOM-CMD-01"),
    ("FW-02", "WEB-01"), ("FW-02", "WS-02"), ("WEB-01", "DOOM-CMD-01"),
    ("WEB-01", "CLOUD-EDGE"), ("DOOM-CMD-01", "API-01"), ("DOOM-CMD-01", "AUTH-01"),
    ("CLOUD-EDGE", "API-01"), ("CLOUD-EDGE", "DB-01"), ("API-01", "DB-01"),
    ("API-01", "ML-01"), ("AUTH-01", "DB-01"), ("AUTH-01", "ML-01"),
    ("AUTH-01", "WS-01"), ("ML-01", "WS-01"), ("WS-02", "AUTH-01"),
]


def now_stamp() -> str:
    return datetime.now().strftime("%H:%M:%S")


class NetworkMonitor:
    def __init__(self) -> None:
        self.devices: Dict[str, Device] = {}
        self.edges: List[Tuple[str, str]] = []
        self.reset()

    def reset(self) -> None:
        self.devices = {
            nid: Device(
                id=nid, label=lbl, ip=ip, mac=mac, type=dtype, rx=rx, ry=ry,
                risk=random.randint(6, 16),
                in_pps=random.randint(25, 50),
                out_pps=random.randint(22, 46),
                last_seen=now_stamp(),
            )
            for nid, lbl, ip, mac, dtype, rx, ry in BASE_NODES
        }
        self.edges = list(BASE_EDGES)

    def get_neighbors(self, node_id: str) -> List[str]:
        res: List[str] = []
        for a, b in self.edges:
            if a == node_id:
                res.append(b)
            elif b == node_id:
                res.append(a)
        return res

    def spawn_rogue(self) -> Device:
        if "ROGUE-99" in self.devices:
            return self.devices["ROGUE-99"]
        rogue = Device(
            id="ROGUE-99",
            label="Unknown Endpoint",
            ip="10.42.88.241",
            mac="DE:AD:BE:EF:99:01",
            type="External",
            rx=0.19,
            ry=0.22,
            status="SUSPICIOUS",
            risk=82,
            in_pps=155,
            out_pps=210,
            last_seen=now_stamp(),
            recommend="Isolate unauthorised MAC DE:AD:BE:EF:99:01 immediately.",
        )
        self.devices[rogue.id] = rogue
        self.edges.extend([("ROGUE-99", "GW-01"), ("ROGUE-99", "WEB-01")])
        return rogue

    def tick(self) -> None:
        stamp = now_stamp()
        for dev in self.devices.values():
            if dev.isolated or dev.status == "DISCONNECTED":
                dev.in_pps = 0
                dev.out_pps = 0
                continue
            dev.last_seen = stamp
            if dev.status == "HEALTHY":
                dev.risk = max(4, min(25, dev.risk + random.randint(-2, 2)))
                dev.in_pps = max(18, min(72, dev.in_pps + random.randint(-6, 6)))
                dev.out_pps = max(16, min(68, dev.out_pps + random.randint(-6, 6)))
            elif dev.status == "SUSPICIOUS":
                dev.risk = max(42, min(79, dev.risk + random.randint(-2, 3)))
            elif dev.status == "COMPROMISED":
                dev.risk = max(78, min(99, dev.risk + random.randint(-2, 3)))
