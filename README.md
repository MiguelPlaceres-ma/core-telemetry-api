# ⚡ EcoPulse Telemetry API — Proyecto Final DevOps (PontiA.tech)

Microservicio RESTful desarrollado en **Python 3.12 + FastAPI** diseñado para la ingestión, validación y evaluación de eficiencia energética de sensores industriales IoT, automatizado mediante flujos completos de **CI/CD con GitHub Actions, Docker Hub y Azure Container Apps**.

## 👥 Integrantes del Equipo
* **Miguel Jose Placeres Malave** — Diseño de arquitectura de la API, motor de reglas de negocio (`service.py`), suite de pruebas automatizadas (`pytest`), ejecuta la batería de pruebas unitarias e integracion con cobertura usando (`pytest --cov`) y Pipeline de Integración (`01-ci-pr-check.yml`).
* **Álvaro Viladés Correa** — Contenedorización multi-stage segura (`Dockerfile`), gestión de secretos/variables en GitHub, Pipeline de Construcción y Publicación en Docker Hub (`02-cd-build-push.yml`) y Pipeline de Despliegue en Azure Container Apps (`03-cd-deploy-azure.yml`).

---

## 🏗️ Arquitectura y Estructura del Repositorio

```text
├── .github/workflows/       # Automatización CI/CD (Integración, Build y Despliegue)
│   ├── 01-ci-pr-checks.yml
│   ├── 02-cd-build-push.yml
│   └── 03-cd-deploy-azure.yml
├── app/                     # Código fuente del microservicio
│   ├── __init__.py
│   ├── config.py            # Configuración tipada mediante variables de entorno
│   ├── main.py              # Endpoints REST y sondas de salud (/health)
│   ├── models.py            # Contratos de datos y validaciones Pydantic v2
│   └── service.py           # Motor de cálculo de eficiencia y detección de anomalías
├── tests/                   # Suite de pruebas unitarias y de integración
│   ├── __init__.py
│   ├── test_api.py
│   └── test_service.py
├── .dockerignore            # Exclusión de archivos innecesarios en el contexto de build
├── .gitignore               # Exclusión de artefactos locales de Python y entornos
├── Dockerfile               # Construcción multi-etapa con usuario sin privilegios
├── requirements.txt         # Dependencias fijadas para reproducibilidad
├── TROUBLESHOOTING.md       # Registro de incidencias técnicas resueltas
└── MEMORIA_PROYECTO.md      # Memoria académica formal del trabajo realizado
```

---

## ⚙️ Funcionamiento de los Pipelines (CI/CD)

1. **`01 - CI Integration & Docker Build Check` (`pull_request` -> `main`)**:
   * ejecuta la batería de pruebas unitarias e integracion con cobertura usando `pytest --cov`.
   * Lanza la batería de pruebas unitarias e integración con `pytest`.
   * Verifica que la imagen Docker compila sin errores antes de permitir el merge a `main`.
2. **`02 - CD Build & Push to Docker Hub` (`push` -> `main`)**:
   * Construye la imagen optimizada usando Docker Buildx y caché de GitHub Actions.
   * Etiqueta la imagen con `latest` y el hash corto del commit (`sha-<commit>`).
   * Publica la imagen en el repositorio público de Docker Hub: `mijua01/core-telemetry-api`.
3. **03 - CD Manual Deploy to Azure Container Apps** (`workflow_dispatch`):
   * **Disparador:** Exclusivamente manual (`workflow_dispatch`) ejecutado sobre el entorno `env`.
   * **Fases** (siguiendo el estándar de Azure CLI):
     * **a. Login to Azure:** Autenticación mediante `azure/login@v3` construyendo el objeto JSON de credenciales desde los secretos del Service Principal.
     * **b. Configure Docker Hub registry:** Vinculación del registro de Docker Hub a la instancia de Azure Container App.
     * **c. Deploy Docker image:** Actualización de la revisión activa en Azure Container Apps exponiendo el puerto `8000`.

---

## Variables y Secretos Configurados en GitHub (`environment: env`)

| Tipo | Nombre | Valor / Descripción |
| :--- | :--- | :--- |
| **Variable** | `DOCKERHUB_USERNAME` | `mijua01` |
| **Variable** | `DOCKERHUB_REPO` | `core-telemetry-api` |
| **Variable** | `AZURE_RESOURCE_GROUP` | Grupo de recursos asignado en Azure |
| **Variable** | `AZURE_CONTAINER_APP_NAME` | Nombre de la instancia Container App asignada |
| **Secret** | `DOCKERHUB_TOKEN` | Token de acceso personal (PAT) de Docker Hub |
| **Secret** | `AZURE_CLIENT_ID` | Client ID del Service Principal de Azure |
| **Secret** | `AZURE_CLIENT_SECRET` | Client Secret del Service Principal de Azure |s
| **Secret** | `AZURE_TENANT_ID` | Tenant ID del directorio de Azure |
| **Secret** | `AZURE_SUBSCRIPTION_ID` | ID de la suscripción de Azure |

---

## 🚀 Ejecución Local y Endpoints Principales

```bash
# 1. Crear entorno virtual e instalar dependencias
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 2. Ejecutar análisis estático y tests
ruff check app tests
pytest -v

# 3. Levantar servidor local
uvicorn app.main:app --reload
```

* **Swagger UI (Documentación interactiva):** `http://localhost:8000/docs`
* **Health Check (Sonda Azure):** `GET /health`
* **Ingesta de Telemetría:** `POST /api/v1/telemetry`
* **Resumen de Métricas:** `GET /api/v1/telemetry/summary`
