import time, random, requests

URL = "http://localhost:8000/telemetry"
link = "s1-s2"

print("Sending telemetry to", URL)
for i in range(30):
    # Two spikes
    if 10 <= i < 14:
        latency = 120 + random.random()*10
        loss = 0.5
    elif 20 <= i < 23:
        latency = 95 + random.random()*5
        loss = 3.0 + random.random()
    else:
        latency = 25 + random.random()*10
        loss = random.random()*0.3

    payload = {"link_id": link, "latency_ms": latency, "loss_pct": loss}
    r = requests.post(URL, json=payload, timeout=3)
    print(i, payload, "=>", r.json().get("status"))
    time.sleep(1)
