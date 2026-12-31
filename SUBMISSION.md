# ProtoForge AI — Prompt to Prototype Hackathon (Product Space)

- **Participant**: Rhinkar Shah (`rhinkar.shah@iitgn.ac.in`)
- **Team Name**: `Itachi_rs`
- **Deadline**: 03 Jan 2027
- **Local Project**: `D:\Antigravity\Hackathons\prompt-to-prototype-2027`

## Pitch & Value Proposition
Product teams lose days translating raw ideas into testable clickable prototypes, structured PRDs, and API contracts. **ProtoForge AI** converts any natural-language product prompt into:
1. A structured **PRD** (Problem, Target Users, MVP Features, Success Metrics)
2. A **REST API Contract**
3. A **live, interactive HTML/CSS/JS clickable prototype** rendered inside a responsive Desktop/Mobile preview with 1-click standalone HTML export and live refinement prompts.

## Tech Stack & Verification
- **Backend**: FastAPI (`app.py`) with optional live Groq Llama-3.3-70B synthesis (`GROQ_API_KEY`) and a zero-key deterministic instant prototype synthesizer for offline/judge demos.
- **Frontend**: Responsive dark-mode studio (`static/index.html`) with sample prompt chips, live refinement input, Desktop/Mobile viewport toggle, and 1-click HTML export.
- **Verified**: `python -m pytest -q` -> `3 passed`.

## Quick Run
```powershell
cd D:\Antigravity\Hackathons\prompt-to-prototype-2027
uvicorn app:app --reload --port 8010
```
