from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "EcoPulse Telemetry API"
    app_version: str = "1.0.0"
    environment: str = "production"
    max_safe_temp_celsius: float = 75.0
    nominal_voltage: float = 230.0

    class Config:
        env_file = ".env"


settings = Settings()