# PROJECT DOOMSDAY: Doom's Network Defence System

> *"The network is under Doom's protection. Every connection is observed. Every threat is identified. Every breach is contained."*

**Team:** DejaVu  
**Event:** DUNESDAY · Track 1: Project Doomsday – The Multiverse Protocol  
**Domain:** Automated Threat Response, AI Anomaly Detection & Live Network Visualisation

---

## Overview

**Project Doomsday** is a full-stack cybersecurity command-and-control prototype engineered around a closed-loop **Detect → Analyse → Classify → Prioritise → Respond → Verify → Report** workflow.

### Core Modules
1. **Live Network Visualisation (`network_monitor.py` + Canvas UI):** 12-node interactive pan/zoom topology with dynamic rogue device joins, animated normal/malicious traffic flows, and visual isolation states.
2. **AI Threat Detection Engine (`threat_detector.py`):** Explicitly separates **ML Anomaly Detection** (rolling z-score / IsolationForest-style statistical scoring) from **Heuristic Rule Signatures** and **Simulated Threat Events**.
3. **Automated Threat Response (`response_engine.py`):** Three operating modes (**MANUAL**, **ASSISTED**, **AUTONOMOUS**), pending approval queue, emergency override lockdown, IP restriction, account disablement, node isolation, and verified rollback.
4. **DOOM Intelligence Core (`doom_ai.py`):** State-grounded AI tactical assistant that answers strictly from live telemetry/SQLite records and executes authorised workflows.
5. **Analytics & SQLite Audit Trail (`database.py`, `analytics.py`):** Persistent SQLite storage (PostgreSQL-ready schema) for devices, threat alerts, and full action audit logs with JSON report export.

---

## Quick Start

### Option A: Instant Standalone Preview (Zero Setup)
Open `frontend/standalone_preview.html` in any modern browser for the complete self-contained interactive demo with all Doctor Doom visual assets embedded.

### Option B: Run Full-Stack FastAPI Backend + WebSocket Engine
```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
- **API Docs (Swagger):** `http://localhost:8000/docs`
- **Live Command UI:** `http://localhost:8000/`
- **WebSocket Telemetry:** `ws://localhost:8000/ws/telemetry`

### Option C: Run React + TypeScript Frontend (Vite)
```bash
cd frontend
npm install
npm run dev
```
Connects automatically to the FastAPI backend at `http://localhost:8000`.

### Option D: Docker Compose
```bash
docker compose up --build
```

---

## Repository Structure

```text
project-doomsday-dejavu/
├── backend/
│   ├── main.py                  # FastAPI REST API + WebSocket telemetry server
│   ├── database.py              # SQLite persistence layer (PostgreSQL-ready)
│   ├── models.py                # Pydantic schemas
│   └── modules/
│       ├── network_monitor.py   # Simulated 12-node topology & dynamic rogue devices
│       ├── threat_detector.py   # ML anomaly + heuristic rule classification
│       ├── threat_intel.py      # Blast-radius & alert correlation
│       ├── response_engine.py   # 7-stage response & MANUAL/ASSISTED/AUTONOMOUS modes
│       ├── doom_ai.py           # Live-state grounded DOOM Intelligence Core
│       └── analytics.py         # Real-time KPIs & engine attribution
├── frontend/
│   ├── standalone_preview.html  # Single-file embedded-asset demo
│   ├── package.json             # React + TypeScript + Tailwind + Recharts + Lucide
│   └── src/
│       ├── App.tsx              # React+TS client connected to FastAPI & WebSockets
│       └── types.ts             # Shared TypeScript interfaces
├── docs/
│   └── Project_Doomsday_Multiverse_Protocol.pptx
└── docker-compose.yml
```

---

## Safety & Simulation Disclaimer

All threat vectors, IP restrictions, account disablements, and node isolations execute inside a **safe in-memory / SQLite simulation environment** by default and never alter host OS networking or production firewall rules.
