from fastapi import FastAPI
from prometheus_client import make_asgi_app
from .models import TelemetryIn
from .incident_detector import detect_incident
from .policy_engine import decide_action
from .actuator import apply_action, list_flows, reset_flows
from .metrics import telemetry_latency_ms, telemetry_loss_pct, incidents_total, actions_total

app = FastAPI(title="Zero‑Touch Telco‑Cloud Orchestrator", version="0.1.0")

# Prometheus metrics endpoint
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/telemetry")
def telemetry(t: TelemetryIn):
    telemetry_latency_ms.labels(link_id=t.link_id).set(t.latency_ms)
    telemetry_loss_pct.labels(link_id=t.link_id).set(t.loss_pct)

    incident = detect_incident(t)
    if not incident:
        return {"status": "ok", "incident": None, "action": None}

    incidents_total.labels(type=incident.type).inc()
    action = decide_action(incident)
    result = apply_action(action)
    actions_total.labels(action=action.action).inc()
    return {"status": "incident", "incident": incident.model_dump(), "action": action.model_dump(), "result": result}

@app.get("/state/flows")
def flows():
    return {"flows": list_flows()}

@app.post("/state/reset")
def reset():
    reset_flows()
    return {"status": "reset"}
