# 🛠️ Bitácora de Resolución de Problemas (Troubleshooting)

Durante el desarrollo e integración de los flujos CI/CD nos enfrentamos a los siguientes retos técnicos y así los resolvimos:

1. **Discrepancia de puertos entre Uvicorn y Azure Container Apps**:
   * *Problema*: Azure Container Apps enrutaba el tráfico externo al puerto 80 por defecto, provocando errores `502 Bad Gateway` al iniciar el contenedor.
   * *Solución*: Estandarizamos el puerto interno en `8000` dentro del `Dockerfile` (`EXPOSE 8000`) y configuramos explícitamente `targetPort: 8000` en el step `azure/container-apps-deploy-action@v2` del workflow de despliegue.

2. **Permisos de escritura en caché al usar usuario no-root en Docker**:
   * *Problema*: Al ejecutar el contenedor con `appuser` por seguridad, Python intentaba generar archivos `.pyc` en directorios sin permisos de escritura.
   * *Solución*: Añadimos la variable de entorno `ENV PYTHONDONTWRITEBYTECODE=1` en la etapa final del `Dockerfile`.

3. **Protección de la rama `main` frente a código roto**:
   * *Problema*: Necesitábamos garantizar que ningún Pull Request se fusionara sin pasar los tests ni validar el `Dockerfile`.
   * *Solución*: Configuramos el workflow `01-ci-integration.yml` con el evento `pull_request` apuntando a `main` y activamos *Branch Protection Rules* exigiendo el estado en verde de los jobs `quality-and-tests` y `docker-build-verification`.
