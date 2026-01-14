import os, yaml
from .models import Incident, Action

def _load_policies():
    path = os.environ.get("POLICIES_PATH", "policies/policies.yaml")
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or []

def decide_action(incident: Incident) -> Action:
    policies = _load_policies()
    for p in policies:
        when = p.get("when", {})
        if when.get("incident_type") != incident.type:
            continue
        if incident.severity < int(when.get("severity_gte", 1)):
            continue
        then = p.get("then", {})
        return Action(action=then.get("action", "NONE"), params=then.get("params", {}))
    return Action(action="NONE", params={})
