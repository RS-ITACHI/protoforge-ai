"""
ProtoForge AI — Prompt-to-Interactive-Prototype Studio
Built for Prompt to Prototype Hackathon (Product Space, Jan 2027)
Participant: Rhinkar Shah | Team: Itachi_rs
"""
import json
import os
import re
import urllib.request
from pathlib import Path
from typing import Optional

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

APP_DIR = Path(__file__).parent
STATIC_DIR = APP_DIR / "static"
STATIC_DIR.mkdir(exist_ok=True)

app = FastAPI(title="ProtoForge AI", version="1.0.0")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class PrototypeRequest(BaseModel):
    prompt: str
    refinement: Optional[str] = ""
    theme: Optional[str] = "dark"


def _call_llm_if_configured(prompt: str, refinement: str = "") -> Optional[dict]:
    """Optional live Gemini/Groq synthesis when API key is present in env."""
    groq_key = os.getenv("GROQ_API_KEY", "").strip()
    if not groq_key:
        return None
    sys_msg = (
        "You are ProtoForge AI, an expert Product Manager & Full-Stack Prototyper. "
        "Return ONLY valid JSON with keys: title, tagline, prd (dict with problem, users, mvp_features list, metrics list), "
        "api_endpoints (list of 'METHOD /path - desc'), and prototype_html (a complete self-contained interactive HTML5 string "
        "with inline CSS & JS implementing a real working interactive UI for the prompt)."
    )
    user_msg = f"Product Prompt: {prompt}"
    if refinement:
        user_msg += f"\nRefinement Request: {refinement}"
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": sys_msg},
            {"role": "user", "content": user_msg},
        ],
        "temperature": 0.35,
        "response_format": {"type": "json_object"},
    }
    try:
        req = urllib.request.Request(
            "https://api.groq.com/openai/v1/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {groq_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"]
            parsed = json.loads(content)
            if "prototype_html" in parsed and "prd" in parsed:
                parsed["engine"] = "live_groq_llama33_70b"
                return parsed
    except Exception:
        return None
    return None


def _synthesize_deterministic(prompt: str, refinement: str = "", theme: str = "dark") -> dict:
    """Instant, deterministic, fully interactive prototype synthesizer for offline/zero-key demos."""
    clean = prompt.strip() or "AI Study Planner for Engineering Students"
    words = [w for w in re.findall(r"[A-Za-z0-9]+", clean) if len(w) > 2]
    brand = (words[0].capitalize() if words else "Nova") + "Flow AI"
    low = (clean + " " + refinement).lower()

    domain = "Productivity & Workflow"
    items = [
        ("Smart Priority Queue", "Auto-ranks tasks by deadline & impact", "Active"),
        ("One-Click AI Action Plan", "Breaks vague goals into 15-min sprints", "Ready"),
        ("Live Progress Telemetry", "Tracks velocity and highlights blockers", "Live"),
    ]
    endpoints = [
        "POST /api/v1/items — Create and AI-score a new workflow item",
        "GET /api/v1/dashboard — Retrieve live KPIs, queue, and alerts",
        "POST /api/v1/simulate — Run what-if scenario projection",
    ]
    if any(k in low for k in ["health", "clinic", "patient", "doctor", "medical", "triage"]):
        domain = "Digital Health & Triage"
        items = [
            ("Vital-Sign Risk Triage", "Flags abnormal HR/SpO2/BP in <15ms", "Critical"),
            ("Offline Patient Intake", "Works in low-connectivity rural clinics", "Active"),
            ("Doctor Handoff Summary", "Generates structured SOAP notes instantly", "Ready"),
        ]
        endpoints = [
            "POST /api/v1/triage — Evaluate patient vitals & risk tier",
            "GET /api/v1/queue — Priority-sorted patient waiting queue",
            "POST /api/v1/handoff — Export structured clinical summary",
        ]
    elif any(k in low for k in ["finance", "budget", "expense", "invoice", "fintech", "pay"]):
        domain = "FinTech & Analytics"
        items = [
            ("Cashflow Burn Forecaster", "Projects 90-day runway with anomaly alerts", "Live"),
            ("Auto-Categorized Ledger", "Tags transactions & flags duplicate charges", "Active"),
            ("One-Click CFO Brief", "Exports investor-ready weekly P&L summary", "Ready"),
        ]
        endpoints = [
            "POST /api/v1/transactions/ingest — Categorize & audit entries",
            "GET /api/v1/forecast — 90-day cashflow & burn projection",
            "GET /api/v1/alerts — Real-time anomaly & overspend warnings",
        ]

    bg = "#0b1120" if theme == "dark" else "#f8fafc"
    card_bg = "#111827" if theme == "dark" else "#ffffff"
    fg = "#f1f5f9" if theme == "dark" else "#0f172a"
    muted = "#94a3b8" if theme == "dark" else "#475569"
    accent = "#38bdf8" if "pricing" not in low else "#10b981"

    rows_html = "".join(
        f"""<div class='row' data-idx='{i}'>
          <div><strong>{t}</strong><div class='muted'>{d}</div></div>
          <span class='badge'>{s}</span>
        </div>"""
        for i, (t, d, s) in enumerate(items)
    )
    refine_banner = (
        f"<div class='banner'>Refinement Applied: {refinement}</div>" if refinement.strip() else ""
    )

    proto_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{brand}</title>
<style>
  *{{box-sizing:border-box;font-family:Inter,system-ui,sans-serif}}
  body{{margin:0;background:{bg};color:{fg};padding:22px}}
  .top{{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}}
  .pill{{background:{accent}22;color:{accent};padding:4px 10px;border-radius:999px;font-size:12px;font-weight:600}}
  .grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:18px}}
  .kpi{{background:{card_bg};border:1px solid #33415555;border-radius:12px;padding:14px}}
  .kpi .v{{font-size:24px;font-weight:700;color:{accent};margin-top:4px}}
  .card{{background:{card_bg};border:1px solid #33415555;border-radius:14px;padding:16px;margin-bottom:14px}}
  .row{{display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-bottom:1px solid #33415533}}
  .row:last-child{{border-bottom:none}}
  .muted{{color:{muted};font-size:13px}}
  .badge{{background:{accent}25;color:{accent};padding:4px 10px;border-radius:8px;font-size:12px;font-weight:600}}
  .bar{{display:flex;gap:8px;margin-top:12px}}
  input{{flex:1;padding:10px 12px;border-radius:10px;border:1px solid #33415588;background:{bg};color:{fg}}}
  button{{background:{accent};color:#0b1120;border:none;border-radius:10px;padding:10px 16px;font-weight:700;cursor:pointer}}
  .banner{{background:#10b98122;border:1px solid #10b98155;color:#34d399;padding:8px 12px;border-radius:10px;margin-bottom:14px;font-size:13px}}
</style>
</head>
<body>
  <div class="top">
    <div><h2 style="margin:0">{brand}</h2><div class="muted">{clean}</div></div>
    <span class="pill">{domain}</span>
  </div>
  {refine_banner}
  <div class="grid">
    <div class="kpi"><div class="muted">Active Workflows</div><div class="v" id="k1">3</div></div>
    <div class="kpi"><div class="muted">Avg Latency</div><div class="v">12 ms</div></div>
    <div class="kpi"><div class="muted">Automation Score</div><div class="v" id="k3">94%</div></div>
  </div>
  <div class="card">
    <div style="font-weight:700;margin-bottom:8px">Interactive Core Workflow</div>
    <div id="list">{rows_html}</div>
    <div class="bar">
      <input id="inp" placeholder="Add a new item or test scenario..." />
      <button onclick="addItem()">+ Add Live</button>
    </div>
  </div>
  <script>
    let count = 3;
    function addItem() {{
      const inp = document.getElementById('inp');
      const v = inp.value.trim();
      if (!v) return;
      count++;
      const div = document.createElement('div');
      div.className = 'row';
      div.innerHTML = '<div><strong>' + v.replace(/</g,'&lt;') + '</strong><div class="muted">Added interactively in live prototype</div></div><span class="badge">Live</span>';
      document.getElementById('list').appendChild(div);
      document.getElementById('k1').textContent = count;
      document.getElementById('k3').textContent = Math.min(99, 94 + count) + '%';
      inp.value = '';
    }}
  </script>
</body>
</html>"""

    return {
        "title": brand,
        "tagline": f"Interactive AI Prototype for: {clean}",
        "domain": domain,
        "engine": "deterministic_instant_synthesizer",
        "prd": {
            "problem": f"Teams exploring '{clean}' waste days moving from rough idea to testable interactive UX.",
            "users": f"Product managers, founders, and early adopters in {domain}.",
            "mvp_features": [f"{t}: {d}" for t, d, _ in items],
            "metrics": [
                "Time from raw prompt to clickable prototype < 5 seconds",
                "User task completion rate >= 90% in first-session usability test",
                "Zero-friction export to standalone HTML/React bundle",
            ],
        },
        "api_endpoints": endpoints,
        "prototype_html": proto_html,
    }


@app.get("/", response_class=HTMLResponse)
def index():
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/health")
def health():
    return {"status": "ok", "app": "ProtoForge AI", "team": "Itachi_rs", "participant": "Rhinkar Shah"}


@app.post("/api/generate")
def generate(req: PrototypeRequest):
    live = _call_llm_if_configured(req.prompt, req.refinement or "")
    if live:
        return JSONResponse(live)
    return JSONResponse(_synthesize_deterministic(req.prompt, req.refinement or "", req.theme or "dark"))
