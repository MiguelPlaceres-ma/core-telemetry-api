from fastapi import FastAPI, status
from app.config import settings
from app.models import SensorReadingInput, TelemetryEvaluation
from app.service import TelemetryAnalyzer

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Microservicio de telemetría energética con validación CI/CD en Azure.",
)

# Almacenamiento en memoria para auditoría rápida de estado
_telemetry_history: list[TelemetryEvaluation] = []


@app.get("/health", status_code=status.HTTP_200_OK, tags=["Observabilidad"])
def health_check() -> dict[str, str]:
    """Endpoint utilizado por Azure Container Apps para sondas liveness/readiness."""
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
    }


@app.post(
    "/api/v1/telemetry",
    response_model=TelemetryEvaluation,
    status_code=status.HTTP_201_CREATED,
    tags=["Telemetría"],
)
def ingest_telemetry(payload: SensorReadingInput) -> TelemetryEvaluation:
    """Recibe una lectura de sensor, calcula su eficiencia y registra el estado."""
    evaluation = TelemetryAnalyzer.evaluate_reading(payload)
    _telemetry_history.append(evaluation)
    return evaluation


@app.get(
    "/api/v1/telemetry/summary",
    tags=["Telemetría"],
)
def get_telemetry_summary() -> dict[str, int | float]:
    """Devuelve métricas agregadas de las lecturas procesadas en la instancia actual."""
    total = len(_telemetry_history)
    if total == 0:
        return {"total_readings": 0, "average_efficiency": 100.0, "critical_alerts": 0}

    avg_eff = round(sum(item.efficiency_score for item in _telemetry_history) / total, 2)
    criticals = sum(1 for item in _telemetry_history if item.status == "CRITICAL")

    return {
        "total_readings": total,
        "average_efficiency": avg_eff,
        "critical_alerts": criticals,
    }
