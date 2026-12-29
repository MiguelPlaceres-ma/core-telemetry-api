from datetime import datetime, timezone
from app.config import settings
from app.models import SensorReadingInput, TelemetryEvaluation


class TelemetryAnalyzer:
    """Motor de análisis de eficiencia y detección de anomalías eléctricas."""

    @staticmethod
    def evaluate_reading(reading: SensorReadingInput) -> TelemetryEvaluation:
        alerts: list[str] = []
        penalty = 0.0

        # 1. Evaluación térmica
        if reading.temperature_c > settings.max_safe_temp_celsius:
            excess = reading.temperature_c - settings.max_safe_temp_celsius
            penalty += min(45.0, excess * 2.5)
            alerts.append(f"Sobretemperatura detectada: {reading.temperature_c}°C")

        # 2. Evaluación de estabilidad de voltaje (±10% respecto al nominal)
        voltage_deviation = abs(reading.voltage_v - settings.nominal_voltage)
        tolerance = settings.nominal_voltage * 0.10
        if voltage_deviation > tolerance:
            penalty += 30.0
            alerts.append(f"Fluctuación crítica de voltaje: {reading.voltage_v}V")

        # 3. Evaluación de pico de consumo
        if reading.kwh_consumed > 50.0:
            penalty += 15.0
            alerts.append("Pico de demanda energética superior al umbral base")

        efficiency_score = round(max(0.0, 100.0 - penalty), 2)

        if efficiency_score < 50.0:
            status = "CRITICAL"
        elif efficiency_score < 85.0:
            status = "WARNING"
        else:
            status = "OPTIMAL"

        return TelemetryEvaluation(
            device_id=reading.device_id,
            status=status,
            efficiency_score=efficiency_score,
            alerts=alerts,
            processed_at=datetime.now(timezone.utc),
        )