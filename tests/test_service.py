from app.models import SensorReadingInput
from app.service import TelemetryAnalyzer


def test_optimal_reading():
    reading = SensorReadingInput(
        device_id="SENSOR-01",
        kwh_consumed=12.5,
        temperature_c=42.0,
        voltage_v=231.0,
    )
    result = TelemetryAnalyzer.evaluate_reading(reading)
    assert result.status == "OPTIMAL"
    assert result.efficiency_score == 100.0
    assert len(result.alerts) == 0


def test_critical_overheating_and_voltage():
    reading = SensorReadingInput(
        device_id="SENSOR-02",
        kwh_consumed=65.0,
        temperature_c=95.0,
        voltage_v=180.0,
    )
    result = TelemetryAnalyzer.evaluate_reading(reading)
    assert result.status == "CRITICAL"
    assert result.efficiency_score < 50.0
    assert len(result.alerts) == 3