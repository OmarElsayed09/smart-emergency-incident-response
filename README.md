> **Prototype safety notice:** This is a portfolio simulation, not an operational emergency service. Resource availability, recommendations, safety checks, and human-approval flow are not validated for real incident response. Call local emergency services in an actual emergency. The repository currently includes no verified procedure documents in `data/procedures/`; add reviewed sources before relying on retrieval during experiments.

# Smart Emergency Incident Response

**Multi-agent AI orchestration · RAG · Human-in-the-loop review**

A LangGraph portfolio prototype that transforms a fictional incident report into a simulated response plan. It separates extraction, retrieval, decision generation, evidence checks and human review so each stage can be inspected separately.

![Simulated incident response workflow](docs/screenshot.png)

## Architecture

```mermaid
flowchart TD
    A[Fictional incident report] --> B[Incident extraction]
    B --> C[Location resolution]
    B --> D[Knowledge retrieval]
    B --> E[Simulated resources]
    C --> F[Decision generation]
    D --> F
    E --> F
    F --> G[Safety check]
    G --> H[Evidence verification]
    H --> I[Human review]
    I --> J[Simulated plan and review status]
```

| Stage | Responsibility |
| --- | --- |
| Incident and map agents | Extract incident details and attempt geocoding; demonstration coordinates are unverified if resolution fails. |
| Knowledge RAG agent | Retrieve local procedure passages using Chroma; generic fallback is not verified guidance. |
| Resource agent | Simulate resource availability without dispatch-system access. |
| Decision, safety, evidence | Produce a draft; expose safety flags and unsupported claims for inspection. |
| Human review | Record pending, approved or rejected status and comments; authorization applies only to simulation review. |
| Action plan | Export the simulated plan as text; session review history can be exported as CSV. |

## Run locally

From the repository root:

```bash
python -m venv .venv
```

Activate the environment: Windows PowerShell `.\.venv\Scripts\Activate.ps1`; macOS/Linux `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure `GROQ_API_KEY` locally. Get your key from [Groq Console](https://console.groq.com/keys). Never commit the key.

```bash
python -m streamlit run app.py
```

Open http://localhost:8501. Use fictional reports only. The workflow requires a valid model provider configuration for live generation.

## Review behavior

1. Use a fictional incident in the offline tests.
2. Inspect the fan-out/fan-in trace, evidence summary and unsupported claims.
3. Reject the proposed action and verify the final status and review comments.

Missing procedures, unavailable or ambiguous safety verdicts, and non-boolean evidence approvals block simulated authorization. The Streamlit session exposes review status, history, and export controls.

The [automated workflow checks](https://github.com/OmarElsayed09/smart-emergency-incident-response/actions) exercise graph structure and simulated review behavior. They do not validate real-world recommendations, provider-backed generation or safe emergency coordination. The recent live attempt stopped at the first model call because Groq rejected the configured key.

## Project structure

| Path | Purpose |
| --- | --- |
| `app.py` | Streamlit interface and review controls |
| `graph.py`, `state.py` | LangGraph orchestration and shared state |
| `agents/` | Extraction, map, retrieval, decision, verification and action-plan stages |
| `llm.py` | Groq model setup |
| `data/procedures/` | Local procedure directory (no verified procedure documents are currently included) |
| `requirements.txt`, `.env.example` | Dependencies and environment configuration |

## Next steps

- Add a reviewed procedure corpus and verify source attribution with fictional fixtures.
- Expand deterministic tests for timeouts, ambiguous evidence and repeated approvals.
- Introduce persistent audit history and stronger reviewer authentication before any consideration of wider use.

This project is for education and demonstration only. It is not a replacement for trained emergency personnel, official emergency procedures or dispatch systems.

[Omar Elsayed](https://github.com/OmarElsayed09) · [Portfolio and contact](https://omar-elsayed-portfolio.vercel.app/#contact)

Check the license terms for the code, datasets and models separately before redistribution.
