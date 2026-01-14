from prometheus_client import Counter, Gauge

telemetry_latency_ms = Gauge("telemetry_latency_ms", "Last observed latency in ms", ["link_id"])
telemetry_loss_pct = Gauge("telemetry_loss_pct", "Last observed loss percentage", ["link_id"])
incidents_total = Counter("incidents_total", "Total incidents detected", ["type"])
actions_total = Counter("actions_total", "Total actions applied", ["action"])
