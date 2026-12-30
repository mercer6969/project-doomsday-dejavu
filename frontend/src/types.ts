export interface Device {
  id: string;
  label: string;
  ip: string;
  mac: string;
  type: string;
  rx: number;
  ry: number;
  status: "HEALTHY" | "SUSPICIOUS" | "COMPROMISED" | "ISOLATED" | "DISCONNECTED";
  risk: number;
  in_pps: number;
  out_pps: number;
  alerts: number;
  last_seen: string;
  isolated: boolean;
  recommend: string;
}

export interface ThreatAlert {
  id: string;
  category: string;
  severity: "CRITICAL" | "HIGH" | "MEDIUM" | "LOW";
  source_id: string;
  dest_id: string;
  timestamp: string;
  evidence: string;
  engine: string;
  confidence: number;
  recommended_action: string;
  status: string;
}

export interface TelemetrySnapshot {
  team: string;
  mode: "MANUAL" | "ASSISTED" | "AUTONOMOUS";
  threshold: number;
  kpis: Record<string, number>;
  devices: Device[];
  edges: [string, string][];
  alerts: ThreatAlert[];
  pending_approvals: Array<{ threat_id: string; node_id: string; severity: string; action: string; timestamp: string }>;
  audit_logs: Array<{ timestamp: string; category: string; node_id: string; title: string; detail: string }>;
}
