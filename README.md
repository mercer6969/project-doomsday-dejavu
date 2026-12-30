&lt;div align=&quot;center&quot;&gt;

# PROJECT DOOMSDAY
### Doom's Network Defence System — Automated Threat Response & Live Network Visualisation

> *"The network is under Doom's protection. Every connection is observed. Every threat is identified. Every breach is contained."*

[](https://mercer6969.github.io/project-doomsday-dejavu/)
[Live API Docs](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fdocs)
[Live State JSON](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fapi%2Fstate)







&lt;/div&gt;

---

## Overview

**PROJECT DOOMSDAY** is a full-stack cybersecurity command centre built by **Team DejaVu** for **DUNESDAY — Track 1: Project Doomsday – The Multiverse Protocol**. It combines real-time network topology visualisation, transparent hybrid threat detection (Machine Learning + Heuristic Rules), automated containment workflows, and a state-grounded AI tactical advisor (**DOOM Intelligence Core**) inside a safe, zero-side-effect simulation sandbox.

Instead of burying security alerts in raw log walls, Project Doomsday turns a 12-node enterprise network into an interactive Latverian cyber-command HUD where operators can watch attacks propagate, inspect *why* each alert fired, and contain compromised hosts in one click—or let the autonomous defence engine isolate them automatically.

---

## System Architecture

The platform pairs a lightweight, responsive **GitHub Pages** command interface with a live **FastAPI** detection and containment backend hosted on **Render**. Every operator action—attack injection, node isolation, mode switching, threshold tuning, and DOOM AI queries—syncs live to the backend and persists to SQLite, with seamless local fallback if the cloud instance is waking from idle.

```mermaid
flowchart LR
    UI["Command Centre UI (GitHub Pages)"] -->|REST POST / GET| API["FastAPI Engine (Render)"]
    API -->|Telemetry & State| MON["12-Node Network Monitor"]
    MON --> DET["Hybrid Threat Detector"]
    DET --> ML["IsolationForest (ML Anomaly)"]
    DET --> HEUR["Deterministic Heuristic Rules"]
    ML --> RESP["7-Stage Response Engine"]
    HEUR --> RESP
    RESP --> DB["SQLite Audit Ledger"]
    RESP --> AI["DOOM Intelligence Core (State-Grounded Advisor)"]
    AI -->|Tactical Briefings| UI
```

---

## 7-Stage Automated Response Pipeline

Every simulated intrusion moves transparently through a deterministic seven-stage containment lifecycle tracked live in the command bar and persisted in the audit trail:

```mermaid
flowchart LR
    S1["1. DETECT"] --> S2["2. ANALYSE"] --> S3["3. CLASSIFY"] --> S4["4. PRIORITISE"] --> S5["5. RESPOND"] --> S6["6. VERIFY"] --> S7["7. REPORT"]
```

---

## Key Capabilities

| Module | What It Does |
| :--- | :--- |
| **Live 12-Node Network Topology** | Interactive pan-and-zoom network map (`EXT-NET`, `GW-01`, `FW-02`, `DOOM-CMD-01`, `WEB-01`, `CLOUD-EDGE`, `API-01`, `AUTH-01`, `DB-01`, `WS-01`, `WS-02`, `IOT-01`, plus dynamic `ROGUE-99`) with live risk heat, animated threat links, and per-node inspection. |
| **Transparent Hybrid Detection** | Clearly separates **ML Anomaly (`IsolationForest`)**, **Heuristic Rule Engine**, and **Simulated Threat Events** with confidence scores, packet telemetry (`in_pps` / `out_pps`), and correlation context—no black-box alerts. |
| **DOOM Intelligence Core** | State-grounded tactical advisor that answers live questions about active compromises, blast radius, containment status, and recommended next actions directly from current network state. |
| **Guided 11-Step Scenario** | Built-in interactive walkthrough designed for live demonstrations, stepping through reconnaissance, escalation, containment, verification, and recovery. |
| **Analytics & SQLite Audit Trail** | Real-time risk-score trends, threat distribution breakdowns, and an immutable ledger of detections, operator decisions, and automated containment actions. |

---

## Operating Modes

Operators can switch defence posture on the fly—and adjust the risk containment threshold (`45`–`95`) in real time:

| Mode | Behaviour | Best Used For |
| :--- | :--- | :--- |
| **MANUAL** | Detects, classifies, and surfaces full telemetry; waits for explicit operator isolation. | Threat hunting & forensic investigation |
| **ASSISTED** | Queues high-risk containment actions for one-click operator approval with impact context. | Human-in-the-loop SOC operations |
| **AUTONOMOUS** | Automatically isolates any node crossing the configured risk threshold and logs full verification. | High-velocity worm, DDoS, or exfiltration containment |

---

## Simulated Attack Scenarios

All threat scenarios run inside a safe simulation sandbox with **zero host OS side-effects**:

| Scenario | Primary Target | Detection Layer | Severity |
| :--- | :--- | :--- | :--- |
| **Port Scanning** | `EXT-NET` → `GW-01` | Heuristic Rule Engine | `MEDIUM` |
| **Brute-Force Login** | `AUTH-01` → `DB-01` | Heuristic Rule Engine | `HIGH` |
| **Denial-of-Service (DDoS)** | `WEB-01` → `API-01` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Data Exfiltration** | `DB-01` → `CLOUD-EDGE` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Lateral Movement / Worm** | `WS-02` → `AUTH-01` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Unauthorised Rogue Device** | `ROGUE-99` → `WEB-01` | Simulated Threat Event | `CRITICAL` |

---

## Technical Deep Dive

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Live REST &amp; WebSocket API Reference&lt;/strong&gt; (Click to expand)&lt;/summary&gt;

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/state` | Returns full network snapshot: devices, active alerts, mode, threshold, and SQLite audit logs |
| `POST` | `/api/simulate/attack` | Injects a threat scenario (`portscan`, `ddos`, `bruteforce`, `exfil`, `worm`, `rogue`) |
| `POST` | `/api/devices/{node_id}/isolate` | Quarantines a compromised host and logs containment |
| `POST` | `/api/devices/{node_id}/restore` | Restores an isolated host back to normal operation |
| `POST` | `/api/mode` | Switches defence posture (`MANUAL`, `ASSISTED`, `AUTONOMOUS`) |
| `POST` | `/api/threshold` | Updates autonomous isolation threshold (`45`–`95`) |
| `POST` | `/api/ai/query` | Queries the state-grounded DOOM Intelligence Core |
| `POST` | `/api/reset` | Resets simulated network topology, alerts, and audit ledger |
| `WS` | `/ws/telemetry` | Streams live 1-second network telemetry snapshots |

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Technology Stack&lt;/strong&gt; (Click to expand)&lt;/summary&gt;

- **Frontend:** HTML5, Tailwind CSS, Chart.js, Interactive Canvas Topology, Chakra Petch / Rajdhani / Share Tech Mono tactical HUD typography (hosted on **GitHub Pages**)
- **Backend:** Python 3.11, FastAPI, Uvicorn, Pydantic v2, WebSockets (containerized with Docker & hosted on **Render**)
- **Detection & Persistence:** Scikit-Learn (`IsolationForest`), NumPy, custom Heuristic Rule Engine, SQLite audit database

&lt;/details&gt;

---

&lt;div align=&quot;center&quot;&gt;

Built by **Team DejaVu** for **DUNESDAY — Track 1: Project Doomsday**

[Launch Command Centre](https://mercer6969.github.io/project-doomsday-dejavu/) · [Explore API Docs](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fdocs) · [Inspect Live State](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fapi%2Fstate)

&lt;/div&gt;
