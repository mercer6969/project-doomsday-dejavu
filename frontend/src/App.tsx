import React, { useEffect, useState } from "react";
import { Shield, ShieldAlert, Cpu, RotateCcw } from "lucide-react";
import type { TelemetrySnapshot } from "./types";

const API = "http://localhost:8000";

export default function App() {
  const [snap, setSnap] = useState<TelemetrySnapshot | null>(null);
  const [aiQuery, setAiQuery] = useState("");
  const [aiReply, setAiReply] = useState("DOOM INTELLIGENCE CORE connected to FastAPI telemetry.");

  useEffect(() => {
    const ws = new WebSocket("ws://localhost:8000/ws/telemetry");
    ws.onmessage = (ev) => setSnap(JSON.parse(ev.data));
    return () => ws.close();
  }, []);

  async function post(path: string, body?: object) {
    const res = await fetch(API + path, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: body ? JSON.stringify(body) : undefined,
    });
    return res.json();
  }

  async function askAI(e: React.FormEvent) {
    e.preventDefault();
    if (!aiQuery.trim()) return;
    const data = await post("/api/ai/query", { query: aiQuery });
    setAiReply(data.reply);
    setAiQuery("");
  }

  if (!snap) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#050907] text-emerald-300 font-mono">
        Connecting to PROJECT DOOMSDAY WebSocket (ws://localhost:8000/ws/telemetry)...
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#050907] text-[#e2ece7] p-6 space-y-5">
      <header className="flex flex-wrap items-center justify-between gap-4 border-b border-[#c99a2e]/40 pb-4">
        <div>
          <span className="text-xs uppercase tracking-widest text-[#e6c26b] font-bold">TEAM DEJAVU · DUNESDAY TRACK 1</span>
          <h1 className="text-2xl font-extrabold text-white">PROJECT DOOMSDAY · Doom's Network Defence System</h1>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          {(["MANUAL", "ASSISTED", "AUTONOMOUS"] as const).map((m) => (
            <button
              key={m}
              onClick={() => post("/api/mode", { mode: m })}
              className={`px-3 py-1.5 rounded text-xs font-bold border ${
                snap.mode === m ? "bg-[#c99a2e]/25 text-amber-200 border-[#c99a2e]" : "bg-black/40 text-slate-400 border-slate-700"
              }`}
            >
              {m}
            </button>
          ))}
          <button onClick={() => post("/api/reset")} className="inline-flex items-center gap-1 px-3 py-1.5 rounded text-xs bg-slate-800 border border-slate-600">
            <RotateCcw className="w-3.5 h-3.5" /> Reset
          </button>
        </div>
      </header>

      <section className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        <div className="p-3 rounded-xl bg-[#0c1613] border border-emerald-500/25">
          <div className="text-xs text-slate-400">Network Health</div>
          <div className="text-2xl font-bold text-emerald-400">{snap.kpis.network_health}%</div>
        </div>
        <div className="p-3 rounded-xl bg-[#0c1613] border border-red-500/25">
          <div className="text-xs text-slate-400">Active Threats</div>
          <div className="text-2xl font-bold text-red-400">{snap.kpis.active_threats}</div>
        </div>
        <div className="p-3 rounded-xl bg-[#0c1613] border border-[#c99a2e]/35">
          <div className="text-xs text-slate-400">Isolated Devices</div>
          <div className="text-2xl font-bold text-amber-300">{snap.kpis.isolated_devices}</div>
        </div>
        <div className="p-3 rounded-xl bg-[#0c1613] border border-slate-700">
          <div className="text-xs text-slate-400">Inbound / Outbound</div>
          <div className="text-xl font-bold text-emerald-300">{snap.kpis.inbound_pps} / {snap.kpis.outbound_pps} pps</div>
        </div>
      </section>

      <section className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        <div className="lg:col-span-7 p-4 rounded-2xl bg-[#0c1613] border border-emerald-500/25 space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="text-sm font-bold uppercase text-white flex items-center gap-2"><Shield className="w-4 h-4 text-emerald-400" /> Live Nodes ({snap.devices.length})</h2>
            <div className="flex gap-1.5">
              {(["ddos", "worm", "rogue"] as const).map((atk) => (
                <button key={atk} onClick={() => post("/api/simulate/attack", { attack_type: atk })} className="px-2.5 py-1 rounded text-xs font-bold bg-red-600/20 text-red-200 border border-red-500/40 uppercase">
                  Inject {atk}
                </button>
              ))}
            </div>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
            {snap.devices.map((d) => (
              <div key={d.id} className="p-2.5 rounded-xl bg-black/45 border border-slate-800 space-y-1">
                <div className="flex justify-between text-xs font-bold">
                  <span>{d.id}</span>
                  <span className={d.status === "COMPROMISED" ? "text-red-400" : d.isolated ? "text-amber-300" : "text-emerald-400"}>{d.status}</span>
                </div>
                <div className="text-[11px] text-slate-400">{d.ip} · Risk {d.risk}</div>
                <div className="flex gap-1 pt-1">
                  <button onClick={() => post(`/api/devices/${d.id}/isolate`)} className="flex-1 text-[10px] py-1 rounded bg-red-600/20 text-red-200 border border-red-500/35">Isolate</button>
                  <button onClick={() => post(`/api/devices/${d.id}/restore`)} className="flex-1 text-[10px] py-1 rounded bg-emerald-600/20 text-emerald-200 border border-emerald-500/35">Restore</button>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="lg:col-span-5 p-4 rounded-2xl bg-[#0c1613] border border-[#c99a2e]/35 flex flex-col justify-between space-y-3">
          <div>
            <h2 className="text-sm font-bold uppercase text-amber-200 flex items-center gap-2"><Cpu className="w-4 h-4" /> DOOM Intelligence Core</h2>
            <p className="mt-3 p-3 rounded-xl bg-emerald-950/60 border border-emerald-500/30 text-xs text-emerald-100 leading-relaxed">{aiReply}</p>
          </div>
          <form onSubmit={askAI} className="flex gap-2">
            <input value={aiQuery} onChange={(e) => setAiQuery(e.target.value)} placeholder="Ask DOOM Core (e.g. 'Which device has the highest risk?')" className="flex-1 px-3 py-2 rounded-lg bg-black/60 border border-slate-700 text-xs text-white" />
            <button type="submit" className="px-3.5 py-2 rounded-lg text-xs font-bold bg-emerald-600/30 text-emerald-100 border border-emerald-400/50">Execute</button>
          </form>
        </div>
      </section>
    </div>
  );
}
