from __future__ import annotations
from typing import Dict, Any, List
from .models import Action

# In-memory flow store (mock SDN actuator)
_flows: List[Dict[str, Any]] = []

def apply_action(action: Action) -> Dict[str, Any]:
    if action.action == "NONE":
        return {"status": "noop"}
    record = {"action": action.action, "params": action.params}
    _flows.append(record)
    return {"status": "applied", "record": record}

def list_flows() -> List[Dict[str, Any]]:
    return list(_flows)

def reset_flows() -> None:
    _flows.clear()
