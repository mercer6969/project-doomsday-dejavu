<div align="center">

<img src="./docs/assets/doom-emblem.png" alt="Latverian Doom Crest Emblem" width="200" />

<br/>

<img src="./docs/assets/banner.svg" alt="PROJECT DOOMSDAY — Doom's Network Defence System" width="100%" />

<br/>

> *"The network is under Doom's protection. Every connection is observed. Every threat is identified. Every breach is contained."*

<br/>

[![Launch Live Demo](https://img.shields.io/badge/LAUNCH_LIVE_DEMO-Command_Centre-10B981?style=for-the-badge&logo=githubpages&logoColor=white)](https://mercer6969.github.io/project-doomsday-dejavu/)
[![Explore Live API](https://img.shields.io/badge/LIVE_BACKEND-Swagger_API_Docs-C99A2E?style=for-the-badge&logo=fastapi&logoColor=white)](https://project-doomsday-dejavu.onrender.com/docs)
[![Inspect Live State](https://img.shields.io/badge/LIVE_TELEMETRY-JSON_State-0B4F35?style=for-the-badge&logo=json&logoColor=white)](https://project-doomsday-dejavu.onrender.com/api/state)

<br/>

![Hackathon](https://img.shields.io/badge/DUNESDAY-Track_1:_The_Multiverse_Protocol-10B981?style=flat-square&labelColor=050907)
![Team](https://img.shields.io/badge/Team-DejaVu-C99A2E?style=flat-square&labelColor=050907)
![Frontend](https://img.shields.io/badge/Frontend-GitHub_Pages-181717?style=flat-square&logo=github&logoColor=white)
![Backend](https://img.shields.io/badge/Backend-FastAPI_on_Render-009688?style=flat-square&logo=fastapi&logoColor=white)
![ML](https://img.shields.io/badge/Detection-IsolationForest_+_Heuristics-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Audit](https://img.shields.io/badge/Audit_Ledger-SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

</div>

<br/>

<img src="./docs/assets/divider.svg" width="100%" />

## What Is Project Doomsday?

<table>
  <tr>
    <td width="34%" align="center" valign="middle">
      <img src="./docs/assets/doom-doctrine.jpg" alt="Doctor Doom — Latverian Cyber Defence Doctrine" width="100%" />
      <br/>
      <sub><strong>Latverian Cyber Defence Doctrine</strong></sub>
    </td>
    <td width="66%" valign="top">
      <p>
        <strong>PROJECT DOOMSDAY</strong> is a full-stack cybersecurity command centre built by <strong>Team DejaVu</strong> for <strong>DUNESDAY — Track 1: Project Doomsday – The Multiverse Protocol</strong>.
      </p>
      <p>
        Traditional Security Operations Centres (SOCs) bury analysts in opaque, text-only alert logs without showing <em>where</em> a threat is moving or <em>why</em> an alert fired. Project Doomsday turns a 12-node enterprise network into an interactive Latverian cyber-command HUD where operators can watch attacks unfold in real time, inspect transparent ML vs. heuristic verdicts, and contain breaches in one click—or let the autonomous engine isolate compromised hosts automatically.
      </p>
      <ul>
        <li><strong>Live 12-Node Network Topology</strong> — Interactive pan-and-zoom map with real-time risk heat, packet telemetry, and animated attack trajectories.</li>
        <li><strong>Transparent Hybrid Detection</strong> — Side-by-side <code>IsolationForest</code> ML anomaly detection and deterministic heuristic rules.</li>
        <li><strong>3 Defence Postures</strong> — Live switching across <code>MANUAL</code>, <code>ASSISTED</code>, and <code>AUTONOMOUS</code> modes with a tunable risk threshold slider.</li>
        <li><strong>DOOM Intelligence Core</strong> — State-grounded tactical AI advisor that reads live telemetry to answer operator questions.</li>
      </ul>
    </td>
  </tr>
</table>

> [!NOTE]
> **Zero Host OS Side-Effects:** Every simulated attack, rogue device, packet surge, and host quarantine runs inside an isolated simulation sandbox—safe for live demos on any browser.

<img src="./docs/assets/divider.svg" width="100%" />

## Command Centre Visual Tour — The 4 Tactical Views

Every module inside the website is built around a distinct Latverian cyber-command station:

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="./docs/assets/doom-header.jpg" alt="Command &amp; Topology View" width="100%" />
      <h3>1. Command &amp; Topology</h3>
      <p>
        Pan and zoom across 12 live network nodes (<code>EXT-NET</code>, <code>GW-01</code>, <code>FW-02</code>, <code>DOOM-CMD-01</code>, <code>WEB-01</code>, <code>CLOUD-EDGE</code>, <code>API-01</code>, <code>AUTH-01</code>, <code>DB-01</code>, <code>WS-01</code>, <code>WS-02</code>, <code>IOT-01</code>, plus dynamic <code>ROGUE-99</code>). Click any node to inspect IP/MAC addresses, packet rates, and risk scores—or quarantine and restore hosts directly.
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="./docs/assets/doom-attack.jpg" alt="Attack Simulation Console" width="100%" />
      <h3>2. Live Attack Injection &amp; Containment</h3>
      <p>
        Trigger 6 realistic cyber-attack scenarios (Port Scan, Brute-Force, DDoS, Data Exfiltration, Lateral Worm, Rogue Device) and watch crimson attack vectors animate across the graph as the 7-stage defence pipeline reacts in real time.
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="./docs/assets/doom-intel.jpg" alt="Threat Intelligence &amp; DOOM Core" width="100%" />
      <h3>3. Threat Intelligence &amp; DOOM AI Core</h3>
      <p>
        Inspect every alert's exact detection engine (<strong>ML Anomaly</strong> vs. <strong>Heuristic Rules</strong>), confidence score, and correlation path—then query the <strong>DOOM Intelligence Core</strong> in plain English (e.g., <em>"Which node should I isolate first?"</em>) for state-grounded tactical guidance.
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="./docs/assets/doom-analytics.jpg" alt="Analytics &amp; SQLite Audit Trail" width="100%" />
      <h3>4. Analytics &amp; SQLite Audit Ledger</h3>
      <p>
        Track live network risk trajectories, threat-category distributions, and containment metrics through interactive charts, backed by a chronological audit trail persisted on the Render FastAPI backend.
      </p>
    </td>
  </tr>
</table>

<img src="./docs/assets/divider.svg" width="100%" />

## How the Project Works (Under the Hood)

Project Doomsday uses a **decoupled full-stack architecture**: the tactical HUD is hosted on **GitHub Pages**, while a containerized **FastAPI + Scikit-Learn + SQLite** backend runs live on **Render**.

### System Architecture

```mermaid
flowchart LR
    subgraph CLIENT["Frontend HUD (GitHub Pages)"]
        MAP["12-Node Pan/Zoom Topology"]
        CTRL["Attack, Mode & Threshold Controls"]
        CHAT["DOOM Intelligence Core UI"]
        CHART["Analytics & Audit Views"]
    end

    subgraph SERVER["FastAPI Backend (Render)"]
        API["REST & WebSocket API"]
        MON["Network Telemetry Monitor"]
        ML["IsolationForest (ML Anomaly)"]
        HEUR["Heuristic Rule Engine"]
        RESP["7-Stage Response Engine"]
        AI["State-Grounded DOOM Advisor"]
        DB["SQLite Audit Ledger"]
    end

    CLIENT <-->|"HTTPS REST Sync (/api/*)"| API
    API --> MON
    MON --> ML
    MON --> HEUR
    ML --> RESP
    HEUR --> RESP
    RESP --> DB
    RESP --> AI
    AI --> API

    style CLIENT fill:#0D2119,stroke:#10B981,color:#FFFFFF
    style SERVER fill:#101916,stroke:#C99A2E,color:#FFFFFF
    style ML fill:#0B4F35,stroke:#10B981,color:#FFFFFF
    style HEUR fill:#0B4F35,stroke:#10B981,color:#FFFFFF
    style RESP fill:#2A0F12,stroke:#DC2626,color:#FFFFFF
    style DB fill:#050907,stroke:#CBD5E1,color:#FFFFFF
```

### Live Request Lifecycle (What Happens When You Click)

```mermaid
sequenceDiagram
    actor User as Operator (Browser)
    participant UI as Command Centre HUD
    participant API as FastAPI Backend (Render)
    participant DET as ML + Heuristic Detector
    participant DB as SQLite Audit Ledger

    User->>UI: Clicks "Inject DDoS" or sends DOOM Chat query
    UI->>UI: Animates live attack trajectory & risk spike on map
    UI->>API: POST /api/simulate/attack (or /api/ai/query)
    API->>DET: Scores packet telemetry (IsolationForest + Heuristic Rules)
    DET-->>API: Returns classified alert, confidence score & blast radius
    API->>DB: Logs timestamped detection & containment record
    API-->>UI: Returns JSON response & keeps API: RENDER LIVE green
    Note over UI,API: If Render free tier is waking up, HUD seamlessly uses Local Fallback until live sync reconnects
```

### The 7-Stage Automated Response Pipeline

<img src="./docs/assets/pipeline.svg" alt="7-Stage Automated Defence Pipeline" width="100%" />

| Stage | Engine Responsibility |
| :--- | :--- |
| **01 · DETECT** | Tracks inbound/outbound packet rates (`in_pps`, `out_pps`) and rogue join events across all 12 hosts. |
| **02 · ANALYSE** | Runs `IsolationForest` anomaly scoring alongside deterministic security rules. |
| **03 · CLASSIFY** | Labels the exact attack class, detection source, and confidence percentage. |
| **04 · PRIORITISE** | Assigns severity (`MEDIUM`, `HIGH`, `CRITICAL`) and maps downstream blast radius. |
| **05 · RESPOND** | Acts according to mode: alerts (`MANUAL`), queues approval (`ASSISTED`), or auto-isolates (`AUTONOMOUS`). |
| **06 · VERIFY** | Confirms traffic suppression and host quarantine state on the topology graph. |
| **07 · REPORT** | Commits the event to the SQLite audit ledger and updates live analytics charts. |

<img src="./docs/assets/divider.svg" width="100%" />

## How a User Interacts with the Website

### Step 1 — Enter the Command Centre & Verify Live Sync
1. Open the **[Live Command Centre](https://mercer6969.github.io/project-doomsday-dejavu/)**.
2. Review the **Latverian Cyber Defence Doctrine** briefing modal and click **Enter Command Centre** *(reopen anytime via the top-left Doom emblem)*.
3. Check the live status pill in the top-right header:
   - **`API: RENDER LIVE` (Green)** — Connected live to the FastAPI backend on Render; every action is logged and persisted.
   - **`API: LOCAL FALLBACK` (Amber)** — Render's free tier is waking from idle (~30–60s); all controls remain immediately interactive and automatically reconnect.

> [!TIP]
> **First time exploring?** Click **Start Guided Demo** in the top bar for a built-in **11-step interactive walkthrough** covering baseline monitoring, threat injection, AI triage, automated containment, and recovery.

### Step 2 — Compare All 3 Operating Modes & Risk Thresholds

Switch modes in the command bar and re-run an attack to see the defence engine adapt:

| Mode | What Happens on Screen |
| :--- | :--- |
| **MANUAL** | Threats are detected, visualised, and logged—nothing is isolated until you inspect the node and click **Isolate Node**. |
| **ASSISTED** | High-risk threats appear in the **Pending Approvals** queue with a recommended action for one-click operator sign-off. |
| **AUTONOMOUS** | Any node whose risk crosses your **Risk Threshold Slider (`45`–`95`)** is automatically quarantined in real time and verified. |

### Step 3 — Test All 6 Simulated Attack Scenarios

| Attack Control | Target Vector | Detection Layer | Severity |
| :--- | :--- | :--- | :--- |
| **Port Scan** | `EXT-NET` → `GW-01` | Heuristic Rule Engine | `MEDIUM` |
| **Brute-Force** | `AUTH-01` → `DB-01` | Heuristic Rule Engine | `HIGH` |
| **DDoS Surge** | `WEB-01` → `API-01` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Data Exfiltration** | `DB-01` → `CLOUD-EDGE` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Lateral Worm** | `WS-02` → `AUTH-01` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Rogue Device** | `ROGUE-99` → `WEB-01` | Simulated Threat Event | `CRITICAL` |

Click **Reset Network** anytime to clear active threats, restore all 12 hosts to healthy telemetry, and reset the backend state.

<img src="./docs/assets/divider.svg" width="100%" />

## Technical Reference

<details>
<summary><strong>Live REST &amp; WebSocket API Endpoints</strong> (Click to expand)</summary>

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/state` | Returns live network snapshot: devices, alerts, mode, threshold, and SQLite audit logs |
| `POST` | `/api/simulate/attack` | Injects a threat scenario (`portscan`, `ddos`, `bruteforce`, `exfil`, `worm`, `rogue`) |
| `POST` | `/api/devices/{node_id}/isolate` | Quarantines a compromised host and logs containment |
| `POST` | `/api/devices/{node_id}/restore` | Restores an isolated host back to normal operation |
| `POST` | `/api/mode` | Switches defence posture (`MANUAL`, `ASSISTED`, `AUTONOMOUS`) |
| `POST` | `/api/threshold` | Updates autonomous isolation risk threshold (`45`–`95`) |
| `POST` | `/api/ai/query` | Queries the state-grounded DOOM Intelligence Core |
| `POST` | `/api/reset` | Resets simulated network topology, alerts, and audit ledger |
| `WS` | `/ws/telemetry` | Streams live 1-second network telemetry snapshots |

</details>

<details>
<summary><strong>Technology Stack</strong> (Click to expand)</summary>

- **Frontend HUD:** HTML5, Tailwind CSS, Interactive Canvas Topology, Chart.js, Chakra Petch / Rajdhani / Share Tech Mono HUD typography (**GitHub Pages**)
- **Backend Engine:** Python 3.11, FastAPI, Uvicorn, Pydantic v2, WebSockets, Docker (**Render**)
- **Detection & Persistence:** Scikit-Learn (`IsolationForest`), NumPy, Heuristic Rule Engine, SQLite Audit Database

</details>

<br/>

<div align="center">

<img src="./docs/assets/doom-emblem.png" alt="Team DejaVu — Project Doomsday" width="100" />

**Built by Team DejaVu(Avneesh and Shreya) for DUNESDAY — Track 1: Project Doomsday – The Multiverse Protocol**

[Launch Live Command Centre](https://mercer6969.github.io/project-doomsday-dejavu/) · [Explore Swagger API Docs](https://project-doomsday-dejavu.onrender.com/docs) · [Inspect Live Backend State](https://project-doomsday-dejavu.onrender.com/api/state)

</div>
