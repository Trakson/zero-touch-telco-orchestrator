from .models import TelemetryIn, Incident

# Simple rule-based detector (extendable)
def detect_incident(t: TelemetryIn) -> Incident | None:
    # Congestion proxy: latency threshold
    if t.latency_ms >= 80:
        sev = 2 if t.latency_ms >= 120 else 1
        return Incident(type="CONGESTION", severity=sev, details={"latency_ms": t.latency_ms, "link_id": t.link_id})

    # Loss threshold
    if t.loss_pct >= 2.0:
        sev = 2 if t.loss_pct >= 5.0 else 1
        return Incident(type="HIGH_LOSS", severity=sev, details={"loss_pct": t.loss_pct, "link_id": t.link_id})

    return None
