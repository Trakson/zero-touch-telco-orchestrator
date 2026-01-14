from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class TelemetryIn(BaseModel):
    link_id: str = Field(..., examples=["s1-s2"])
    latency_ms: float = Field(..., ge=0)
    loss_pct: float = Field(0.0, ge=0, le=100)
    throughput_mbps: Optional[float] = Field(None, ge=0)
    ts: Optional[str] = Field(None, description="ISO timestamp (optional)")

class Incident(BaseModel):
    type: str
    severity: int = 1
    details: Dict[str, Any] = {}

class Action(BaseModel):
    action: str
    params: Dict[str, Any] = {}
