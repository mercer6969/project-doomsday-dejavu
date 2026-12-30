# PROJECT DOOMSDAY — Doom's Network Defence System

> *"The network is under Doom's protection. Every connection is observed. Every threat is identified. Every breach is contained."*

**Team:** DejaVu · **Event:** DUNESDAY — Track 1: Project Doomsday (The Multiverse Protocol)  
**Live Interactive Prototype:** [https://mercer6969.github.io/project-doomsday-dejavu/](https://mercer6969.github.io/project-doomsday-dejavu/)

---

## Overview

**Project Doomsday** is a full-stack cybersecurity command-and-control prototype inspired by Doctor Doom's Latverian engineering aesthetic. Rather than stopping at passive alert logs, it unifies **live network topology visualisation**, **transparent ML and heuristic threat detection**, **automated multi-mode containment**, and a **state-grounded AI tactical advisor** into one closed-loop defence platform.

Built to address all three pillars of Track 1—**detecting cyber threats, identifying compromised systems, and containing active breaches**—every KPI, graph node, alert, and AI response in the interface is driven directly by live application state.

---

## Key Capabilities

### 1. Live Pan & Zoom Network Topology
- Real-time interactive map covering the **Central Command Server (`DOOM-CMD-01`)**, perimeter gateways, firewalls, web/API/auth/database servers, cloud infrastructure, internal workstations, and external uplinks.
- Dynamic visual states: **emerald** (healthy), **amber** (suspicious), **pulsing crimson** (compromised), and **gold hexagonal containment shields with severed dashed links** (isolated).
- Animated packet flows distinguish normal telemetry from suspicious scans and active attack bursts, with support for dynamic unauthorised device joins (`ROGUE-99`), pan/zoom controls, and status/type filtering.
- Clicking any node opens its **Device Intelligence Panel** with IP, MAC address, inbound/outbound packet rates, risk score, active alerts, policy flags, and one-click containment or verification controls.

### 2. Transparent AI Threat Detection Engine
- Clearly separates **ML Anomaly Detection (`IsolationForest` / statistical deviation)**, **Heuristic Rule Signatures**, and **Simulated Threat Events**—never disguising simple threshold rules as AI.
- Classifies threats across **CRITICAL, HIGH, MEDIUM, and LOW** severities, including Port Scanning, DDoS Floods, Brute-Force Authentication, Potential Data Exfiltration, Lateral Movement Worms, and Unauthorised Devices.
- Every alert includes a unique Threat ID, source-to-destination mapping, detection engine attribution, confidence score, evidence summary, blast-radius correlation, and recommended defensive action.

### 3. Automated Threat Response & Three Operating Modes
Implements a live **7-stage response workflow**:
`DETECT → ANALYSE → CLASSIFY → PRIORITISE → RESPOND → VERIFY → REPORT`

- **MANUAL MODE:** Operator inspects alerts and triggers defensive actions directly.
- **ASSISTED MODE:** Threat engine recommends containment actions into a live **Pending Approvals Queue** for human-in-the-loop sign-off.
- **AUTONOMOUS MODE:** Pre-authorised risk policies automatically isolate compromised nodes exceeding the configured containment threshold.
- Supports **Endpoint Isolation / Quarantine**, **IP Restriction**, **Account Disablement**, **Emergency Override Lockdown**, **Verified Post-Incident Rollback**, and **Executive Incident Report Export (JSON)**.

### 4. DOOM Intelligence Core
- State-grounded tactical AI console that answers natural-language operational queries strictly from real-time network telemetry, active alerts, and audit records.
- Capable of summarising overall network posture, identifying the highest-risk node, explaining the latest critical alert, and executing authorised containment workflows (respecting the active operating mode).

### 5. Real-Time Analytics & Audit Trail
- Live rolling charts tracking peak network risk score alongside inbound and outbound traffic rates, plus ML vs. Heuristic detection attribution.
- Filterable security event log capturing every new connection, threat alert, containment action, and operator rollback.

---

## Live Demo Walkthrough

Open the **[Live Prototype](https://mercer6969.github.io/project-doomsday-dejavu/)** and try:
1. **Guided Scenario:** Click **Run Demo Scenario** in the top bar to watch a healthy network detect a dynamic rogue device (`ROGUE-99`), escalate risk via AI correlation, queue a containment recommendation, and isolate the intruder upon approval.
2. **Autonomous vs. Assisted Containment:** Switch between **ASSISTED** and **AUTONOMOUS** modes and inject **Lateral Worm**, **DDoS Flood**, or **Data Exfiltration** from the Safe Simulation Lab.
3. **DOOM Intelligence Core:** Open the **DOOM Intelligence Core** tab and ask *"Which device has the highest risk?"*, *"Explain the latest critical alert"*, or *"Isolate highest risk device"*.

---

## System Architecture

| Layer | Technologies | Responsibility |
| :--- | :--- | :--- |
| **Frontend Command UI** | React, TypeScript, Tailwind CSS, HTML5 Canvas, Chart.js, Lucide | Pan/zoom topology, threat investigation, DOOM Core console, live analytics |
| **Backend & Real-Time API** | Python, FastAPI, WebSockets, Pydantic | Modular REST endpoints and 1 Hz real-time telemetry streaming |
| **Detection & Response** | Independent Python modules (`network_monitor`, `threat_detector`, `threat_intel`, `response_engine`, `doom_ai`) | Traffic simulation, ML + heuristic scoring, 7-stage containment orchestration |
| **Persistence & Packaging** | SQLite (PostgreSQL-ready schema), Docker Compose | Alert history, action audit trail, reproducible containerised deployment |

---

## Safety & Simulation Notice

All network telemetry, attack vectors, IP restrictions, and node isolations operate inside a **safe sandboxed simulation environment** by default so the platform can be demonstrated reliably without altering host OS networking or production firewall rules.

---

**Built by Team DejaVu(Avneesh and Shreya) for DUNESDAY · Track 1: Project Doomsday**
