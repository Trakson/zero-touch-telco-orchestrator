from src.app.models import TelemetryIn
from src.app.incident_detector import detect_incident

def test_congestion():
    inc = detect_incident(TelemetryIn(link_id="x", latency_ms=100, loss_pct=0))
    assert inc is not None
    assert inc.type == "CONGESTION"

def test_no_incident():
    inc = detect_incident(TelemetryIn(link_id="x", latency_ms=20, loss_pct=0.1))
    assert inc is None
