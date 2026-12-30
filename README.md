&lt;div align=&quot;center&quot;&gt;

# PROJECT DOOMSDAY
### Doom's Network Defence System — Automated Threat Response & Live Network Visualisation

> *"The network is under Doom's protection. Every connection is observed. Every threat is identified. Every breach is contained."*

<br/>

[](https://mercer6969.github.io/project-doomsday-dejavu/)
[Explore Live API](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fdocs)
[Inspect Live Telemetry](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fapi%2Fstate)

<br/>








&lt;/div&gt;

---

## What Is Project Doomsday?

**PROJECT DOOMSDAY** is an interactive, full-stack cybersecurity command centre created by **Team DejaVu** for **DUNESDAY — Track 1: Project Doomsday – The Multiverse Protocol**.

Modern Security Operations Centres (SOCs) often drown operators in opaque, text-heavy alert logs without showing *where* an intrusion is spreading or *why* a detector flagged it. Project Doomsday solves this by combining:

- **Live 12-Node Network Visualisation** — an interactive pan-and-zoom command map showing real-time node health, packet volume, risk heat, and animated attack trajectories.
- **Transparent Hybrid Threat Detection** — side-by-side **Machine Learning (`IsolationForest`)** and **Deterministic Heuristic Rules** so every alert explicitly states *which* engine triggered it and *why*.
- **Configurable Automated Containment** — switch seamlessly between **MANUAL**, **ASSISTED**, and **AUTONOMOUS** defence postures with a live risk threshold slider.
- **DOOM Intelligence Core** — a state-grounded tactical AI advisor that reads live network telemetry to brief operators on active compromises, blast radius, and recommended isolation steps.

> [!NOTE]
> **Safe Simulation Sandbox:** All attacks, packet spikes, rogue devices, and host isolations run inside a self-contained simulation engine with **zero host OS or real network side-effects**.

---

## How the Project Works (Under the Hood)

Project Doomsday runs as a **decoupled full-stack platform**: the Latverian cyber-command HUD is served statically from **GitHub Pages**, while a containerized **FastAPI + Scikit-Learn + SQLite** engine runs live on **Render**.

### 1. System Architecture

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
        DB["SQLite Audit Database"]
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
    style RESP fill:#1F2937,stroke:#C99A2E,color:#FFFFFF
    style DB fill:#050907,stroke:#CBD5E1,color:#FFFFFF
```

### 2. What Happens When an Attack Fires (Live Request Lifecycle)

```mermaid
sequenceDiagram
    actor User as Operator (Browser)
    participant UI as Command Centre HUD
    participant API as FastAPI Backend (Render)
    participant DET as ML + Heuristic Detector
    participant DB as SQLite Audit Ledger

    User->>UI: Clicks "Inject DDoS" or sends DOOM Chat query
    UI->>UI: Animates live attack vector & risk spike on topology
    UI->>API: POST /api/simulate/attack (or /api/ai/query)
    API->>DET: Evaluates packet telemetry (IsolationForest + Rules)
    DET-->>API: Generates classified alert, confidence score & correlation
    API->>DB: Writes timestamped detection & containment event
    API-->>UI: Returns JSON response & keeps API: RENDER LIVE badge green
    Note over UI,API: If Render is waking from idle, HUD seamlessly uses Local Fallback until live sync reconnects
```

### 3. The 7-Stage Automated Response Pipeline

Every detected threat is tracked step-by-step through a seven-stage defence lifecycle visible at the top of the Command Centre:

```mermaid
flowchart LR
    S1["1. DETECT"] --> S2["2. ANALYSE"] --> S3["3. CLASSIFY"] --> S4["4. PRIORITISE"] --> S5["5. RESPOND"] --> S6["6. VERIFY"] --> S7["7. REPORT"]

    style S1 fill:#0D2119,stroke:#10B981,color:#FFFFFF
    style S2 fill:#0D2119,stroke:#10B981,color:#FFFFFF
    style S3 fill:#0D2119,stroke:#10B981,color:#FFFFFF
    style S4 fill:#0D2119,stroke:#C99A2E,color:#FFFFFF
    style S5 fill:#7F1D1D,stroke:#DC2626,color:#FFFFFF
    style S6 fill:#0B4F35,stroke:#10B981,color:#FFFFFF
    style S7 fill:#101916,stroke:#CBD5E1,color:#FFFFFF
```

| Stage | What the Engine Does |
| :--- | :--- |
| **1. DETECT** | Monitors inbound/outbound packet rates (`in_pps`, `out_pps`) and device join events across all 12 nodes. |
| **2. ANALYSE** | Scores abnormal traffic bursts with `IsolationForest` and evaluates signature/behaviour rules. |
| **3. CLASSIFY** | Tags the intrusion type (DDoS, Exfiltration, Lateral Worm, Brute-Force, Port Scan, or Rogue Device) and assigns a confidence score. |
| **4. PRIORITISE** | Ranks threat severity (`MEDIUM`, `HIGH`, `CRITICAL`) and calculates connected blast radius. |
| **5. RESPOND** | Executes mode-specific action: alerts operator (`MANUAL`), queues approval (`ASSISTED`), or auto-quarantines (`AUTONOMOUS`). |
| **6. VERIFY** | Confirms traffic drop and node isolation status on the topology map. |
| **7. REPORT** | Commits a permanent entry to the SQLite audit ledger and updates analytics charts. |

---

## How a User Interacts with the Website

Whether you are a judge exploring the live demo or an operator testing automated containment, here is the end-to-end flow inside the Command Centre:

### Step 1 — Enter the Command Centre & Check Live Sync
1. Open the **[Live Command Centre](https://mercer6969.github.io/project-doomsday-dejavu/)**.
2. Read the **Latverian Cyber Defence Doctrine** briefing modal and click **Enter Command Centre** (you can reopen this modal anytime by clicking the Doom emblem in the top-left corner).
3. Check the status pill in the top header:
   - **`API: RENDER LIVE` (Green)** — Connected live to the FastAPI backend on Render.
   - **`API: LOCAL FALLBACK` (Amber)** — The free-tier Render server is waking up (~30–60s); all controls remain immediately usable and reconnect automatically once awake.

> [!TIP]
> **Want a 2-minute guided tour?** Click **Start Guided Demo** in the command bar to launch the built-in **11-step interactive walkthrough**, which guides you through baseline telemetry, threat injection, AI triage, automated containment, and host recovery.

---

### Step 2 — Explore the 4 Tactical Views

&lt;table&gt;
  &lt;tr&gt;
    &lt;th width=&quot;28%&quot;&gt;Workspace View&lt;/th&gt;
    &lt;th&gt;What You Can Do There&lt;/th&gt;
  &lt;/tr&gt;
  &lt;tr&gt;
    &lt;td&gt;&lt;strong&gt;1. Command &amp;amp; Topology&lt;/strong&gt;&lt;/td&gt;
    &lt;td&gt;
      Pan and zoom across the 12-node network graph (&lt;code&gt;EXT-NET&lt;/code&gt; through &lt;code&gt;DB-01&lt;/code&gt;, &lt;code&gt;AUTH-01&lt;/code&gt;, &lt;code&gt;WS-02&lt;/code&gt;, and dynamic &lt;code&gt;ROGUE-99&lt;/code&gt;). Click any node to inspect its IP, MAC, packet rates, and risk score—then click &lt;strong&gt;Isolate Node&lt;/strong&gt; or &lt;strong&gt;Restore Node&lt;/strong&gt; directly. Use the attack console to inject any of the 6 threat scenarios and watch live red threat vectors animate across the graph.
    &lt;/td&gt;
  &lt;/tr&gt;
  &lt;tr&gt;
    &lt;td&gt;&lt;strong&gt;2. Threat Intelligence&lt;/strong&gt;&lt;/td&gt;
    &lt;td&gt;
      Inspect every active alert with full transparency: see whether it was flagged by &lt;strong&gt;ML Anomaly (IsolationForest)&lt;/strong&gt; or the &lt;strong&gt;Heuristic Rule Engine&lt;/strong&gt;, view the exact packet surge or rule trigger, review confidence percentages, and approve pending containment actions when running in &lt;strong&gt;ASSISTED&lt;/strong&gt; mode.
    &lt;/td&gt;
  &lt;/tr&gt;
  &lt;tr&gt;
    &lt;td&gt;&lt;strong&gt;3. DOOM Intelligence Core&lt;/strong&gt;&lt;/td&gt;
    &lt;td&gt;
      Ask the state-grounded AI advisor natural-language questions (or click quick tactical prompts) such as &lt;em&gt;&quot;Which nodes are compromised?&quot;&lt;/em&gt;, &lt;em&gt;&quot;Explain the latest threat&quot;&lt;/em&gt;, or &lt;em&gt;&quot;What should I isolate first?&quot;&lt;/em&gt;. Responses pull directly from live network state rather than static canned text.
    &lt;/td&gt;
  &lt;/tr&gt;
  &lt;tr&gt;
    &lt;td&gt;&lt;strong&gt;4. Analytics &amp;amp; Audit&lt;/strong&gt;&lt;/td&gt;
    &lt;td&gt;
      Monitor real-time risk-score trajectories, threat-type distributions, and containment metrics via live charts, alongside a chronological audit trail recording every detection, mode change, and quarantine action.
    &lt;/td&gt;
  &lt;/tr&gt;
&lt;/table&gt;

---

### Step 3 — Test Defence Modes & Thresholds

Try injecting the same attack (for example, **DDoS on `WEB-01`** or **Lateral Worm on `WS-02`**) across all three operating postures to see how the defence engine adapts:

| Operating Mode | User Experience & Behaviour |
| :--- | :--- |
| **MANUAL** | Threat is detected, visualised, and logged—nothing is isolated until you inspect the node and click **Isolate**. |
| **ASSISTED** | High-risk threats appear in the **Pending Approvals** queue with a recommended containment action for one-click operator sign-off. |
| **AUTONOMOUS** | Any node whose risk score crosses your **Risk Threshold Slider (`45`–`95`)** is automatically quarantined in real time, advancing the pipeline straight to **VERIFY** and **REPORT**. |

---

### Step 4 — Trigger All 6 Simulated Attack Scenarios

| Attack Button | Target Path | Detection Engine | Severity |
| :--- | :--- | :--- | :--- |
| **Port Scan** | `EXT-NET` → `GW-01` | Heuristic Rule Engine | `MEDIUM` |
| **Brute-Force** | `AUTH-01` → `DB-01` | Heuristic Rule Engine | `HIGH` |
| **DDoS Surge** | `WEB-01` → `API-01` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Data Exfiltration** | `DB-01` → `CLOUD-EDGE` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Lateral Worm** | `WS-02` → `AUTH-01` | ML Anomaly (`IsolationForest`) | `CRITICAL` |
| **Rogue Device** | `ROGUE-99` → `WEB-01` | Simulated Threat Event | `CRITICAL` |

Click **Reset Network** at any time to clear alerts, restore all 12 nodes to healthy baseline telemetry, and reset the backend state.

---

## Technical Reference

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Live REST &amp;amp; WebSocket API Endpoints&lt;/strong&gt; (Click to expand)&lt;/summary&gt;

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/state` | Returns full network snapshot: devices, alerts, operating mode, threshold, and SQLite audit logs |
| `POST` | `/api/simulate/attack` | Injects a threat scenario (`portscan`, `ddos`, `bruteforce`, `exfil`, `worm`, `rogue`) |
| `POST` | `/api/devices/{node_id}/isolate` | Quarantines a compromised node and records the containment event |
| `POST` | `/api/devices/{node_id}/restore` | Restores an isolated node to normal operation |
| `POST` | `/api/mode` | Switches defence posture (`MANUAL`, `ASSISTED`, `AUTONOMOUS`) |
| `POST` | `/api/threshold` | Sets the autonomous isolation risk threshold (`45`–`95`) |
| `POST` | `/api/ai/query` | Queries the state-grounded DOOM Intelligence Core |
| `POST` | `/api/reset` | Resets simulated topology, active alerts, and audit ledger |
| `WS` | `/ws/telemetry` | Streams live 1-second network telemetry updates |

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;&lt;strong&gt;Technology Stack&lt;/strong&gt; (Click to expand)&lt;/summary&gt;

- **Frontend Command HUD:** HTML5, Tailwind CSS, Interactive Canvas Topology, Chart.js, Chakra Petch / Rajdhani / Share Tech Mono HUD typography (**GitHub Pages**)
- **Backend Engine:** Python 3.11, FastAPI, Uvicorn, Pydantic v2, WebSockets, Docker (**Render**)
- **Detection & Persistence:** Scikit-Learn (`IsolationForest`), NumPy, Deterministic Heuristic Rule Engine, SQLite Audit Database

&lt;/details&gt;

---

&lt;div align=&quot;center&quot;&gt;

Built by **Team DejaVu** for **DUNESDAY — Track 1: Project Doomsday – The Multiverse Protocol**

[Launch Live Command Centre](https://mercer6969.github.io/project-doomsday-dejavu/) · [Explore Swagger API Docs](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fdocs) · [Inspect Live Backend State](https://www.google.com/search?q=https%3A%2F%2Fproject-doomsday-dejavu.onrender.com%2Fapi%2Fstate)

&lt;/div&gt;