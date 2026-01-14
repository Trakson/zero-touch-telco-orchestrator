# Zero‑Touch Telco‑Cloud Orchestrator (FastAPI)

A small **ZSM-style closed-loop automation** prototype:

**Telemetry → Incident Detection → Policy Decision → Actuation**

This repo is designed as a research‑demo starter for **SDN + ZSM + telco‑cloud/edge** topics.

## Features (MVP)
- FastAPI REST API + Swagger UI
- Rule-based incident detection (latency/loss thresholds)
- YAML policy engine (map incidents → actions)
- Mock SDN actuator (stores installed “flows” in memory)
- Demo script to inject telemetry

## Quickstart (local)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.app.main:app --reload --port 8000
```

Open Swagger: http://localhost:8000/docs

## Quickstart (Docker)
```bash
docker compose up --build
```

## Demo
In another terminal:
```bash
python src/app/demo/generate_telemetry.py
```

## API
- `POST /telemetry`  (submit telemetry)
- `GET  /state/flows` (show installed flows)
- `GET  /health`

## Policy format
Policies are stored in `policies/policies.yaml`.
