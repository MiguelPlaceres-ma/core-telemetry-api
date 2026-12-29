---

### 2. Archivo `MEMORIA_PROYECTO.md`
Reemplaza todo el contenido de tu `MEMORIA_PROYECTO.md` con este código:

```markdown
# 📘 Memoria Técnica — Proyecto Final: Introducción a DevOps

* **Máster / Programa:** PontIA.tech
* **Asignatura:** Introducción a DevOps
* **Autores:**
  * Miguel Jose Placeres Malave
  * Álvaro Viladés Correa
* **Repositorio GitHub:** `[PEGAR_AQUI_URL_GITHUB]` *(Colaborador `josecagc@gmail.com` añadido)*
* **Registro Docker Hub:** `https://docker.com`
* **Instancia Desplegada (Azure Container Apps):** `[PEGAR_AQUI_URL_AZURE]`

---

## 1. Introducción y Objetivo del Proyecto

El objetivo de este proyecto es diseñar, desarrollar y automatizar el ciclo de vida completo (CI/CD) de un microservicio moderno bajo principios DevOps y DevSecOps. Para aportar un enfoque práctico cercano a un entorno productivo real, desarrollamos **EcoPulse Telemetry API**, un servicio backend construido en **Python 3.12** con **FastAPI** que procesa lecturas de telemetría energética (consumo en kWh, temperatura y voltaje), evalúa anomalías térmicas o eléctricas y calcula un índice de eficiencia en tiempo real.

---

## 2. Reparto de Responsabilidades y Metodología de Trabajo

El proyecto se estructuró siguiendo una estrategia de **GitHub Flow** con rama principal protegida (`main`), ramas de funcionalidad (`feat/*`, `ci/*`, `docs/*`) y revisión cruzada mediante **Pull Requests**:

### Miguel Jose Placeres Malave
* **Diseño de la Arquitectura de Software:** Separación de responsabilidades en capas (`config.py`, `models.py`, `service.py`, `main.py`).
* **Desarrollo de Lógica de Negocio y Contratos:** Implementación de validaciones estrictas con Pydantic v2 y reglas de detección de anomalías eléctricas/térmicas.
* **Aseguramiento de Calidad (QA):** Creación de la suite de pruebas unitarias e integración (`tests/test_service.py` y `tests/test_api.py`) con `pytest` y configuración de análisis estático con `ruff`.
* **Pipeline de Integración Continua:** Implementación del workflow `01-ci-integration.yml` para bloquear merges defectuosos.

### Álvaro Viladés Correa
* **Contenedorización Optimizada (DevSecOps):** Diseño del `Dockerfile` multi-etapa (`python:3.12-slim`) reduciendo el tamaño final de la imagen y ejecutando el proceso bajo un usuario sin privilegios (`appuser`).
* **Gestión de Configuración y Seguridad:** Estandarización de variables de entorno, `.dockerignore` y configuración de **Secrets y Variables** en GitHub Actions.
* **Pipeline de Construcción y Registro:** Implementación de `02-cd-build-push.yml` con Docker Buildx, caché de capas y etiquetado automático (`latest` y `sha-<commit>`) hacia Docker Hub (`miguelplaceres-ma/ecopulse-api`).
* **Pipeline de Despliegue Continuo:** Implementación de `03-cd-deploy-azure.yml` mediante disparador manual (`workflow_dispatch`) hacia Azure Container Apps.

---

## 3. Arquitectura de los Workflows CI/CD

### 3.1. Pipeline de Integración (`01-ci-integration.yml`)
* **Disparador:** `pull_request` hacia `main`.
* **Fases:**
  1. `quality-and-tests`: Instala dependencias, audita el código fuente con `ruff check` y ejecuta la batería de pruebas con `pytest -v`.
  2. `docker-build-verification`: Depende del éxito de los tests (`needs: quality-and-tests`) y ejecuta una compilación de prueba (`docker build`) para asegurar que el `Dockerfile` no presenta regresiones antes de aprobar el PR.

### 3.2. Pipeline de Construcción (`02-cd-build-push.yml`)
* **Disparador:** `push` / merge en `main`.
* **Fases:**
  1. Autenticación segura en Docker Hub mediante `vars.DOCKERHUB_USERNAME` (`miguelplaceres-ma`) y `secrets.DOCKERHUB_TOKEN`.
  2. Extracción de metadatos con `docker/metadata-action@v5` generando etiquetas trazables por SHA de commit y `latest`.
  3. Compilación y publicación en Docker Hub aprovechando caché de GitHub Actions (`type=gha`).

### 3.3. Pipeline de Despliegue (`03-cd-deploy-azure.yml`)
* **Disparador:** Exclusivamente manual (`workflow_dispatch`) ejecutado sobre el entorno `env`.
* **Fases (siguiendo el estándar de Azure CLI):**
  1. `Login to Azure`: Autenticación mediante `azure/login@v3` construyendo el objeto JSON de credenciales desde los secretos del Service Principal.
  2. `Configure Docker Hub registry`: Vinculación del registro de Docker Hub a la instancia de Azure Container App.
  3. `Deploy Docker image`: Actualización de la revisión activa en **Azure Container Apps** exponiendo el puerto `8000`.

---

## 4. Verificación y Estado de Salud

Una vez ejecutado el despliegue manual, la instancia en Azure Container Apps se validó mediante:
1. Consulta al endpoint de observabilidad `GET /health`, confirmando respuesta HTTP `200 OK` con estado `"healthy"`.
2. Envío de cargas de prueba `POST /api/v1/telemetry` verificando el cálculo de eficiencia y la consulta agregada en `GET /api/v1/telemetry/summary`.
```[cite: 1, 3, 4, 5, 6]
