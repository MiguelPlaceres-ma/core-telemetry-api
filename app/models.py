from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field


class SensorReadingInput(BaseModel):
    device_id: str = Field(..., min_length=4, max_length=32, examples=["INV-MAD-001"])
    kwh_consumed: float = Field(..., ge=0.0, description="Energía consumida en kWh")
    temperature_c: float = Field(..., ge=-40.0, le=150.0, description="Temperatura interna")
    voltage_v: float = Field(..., gt=0.0, le=500.0, description="Voltaje medido")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class TelemetryEvaluation(BaseModel):
    device_id: str
    status: Literal["OPTIMAL", "WARNING", "CRITICAL"]
    efficiency_score: float = Field(..., ge=0.0, le=100.0)
    alerts: list[str]
    processed_at: datetime