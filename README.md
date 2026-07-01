# EF-HPC Demo — Solo GitHub + Docker + Azure Web App for Containers

Versión reducida del proyecto, sin Cohere/Gemini/MongoDB. Solo demuestra:
repositorio público → contenerización → despliegue en Azure → CI/CD con GitHub Actions.

## 📁 Estructura

```
.
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── .github/workflows/deploy.yml
```

## Paso a paso (Linux)

### 1. Repositorio en GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/ef-hpc-demo.git
git push -u origin main
```

### 2. Probar localmente (opcional)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

### 3. Build y push de la imagen a Docker Hub
```bash
docker build -t tu-usuario-dockerhub/ef-hpc-demo:latest .
docker login
docker push tu-usuario-dockerhub/ef-hpc-demo:latest
```

Probar el contenedor localmente:
```bash
docker run -p 8501:8501 tu-usuario-dockerhub/ef-hpc-demo:latest
```
Abre `http://localhost:8501`.

### 4. Crear el Web App en Azure
1. Azure Portal → **Crear recurso → Web App**.
2. Publish: **Docker Container**.
3. Pestaña Docker → Image Source: **Docker Hub** → imagen: `tu-usuario-dockerhub/ef-hpc-demo:latest`.
4. Crear y esperar a que inicialice.
5. Abrir la URL del Web App y confirmar que carga.
6. Captura: app corriendo + hora del sistema visible.

### 5. Conectar GitHub Actions
1. En Azure: Web App → **Overview → Get publish profile** (descarga el XML).
2. En GitHub → repo → **Settings → Secrets and variables → Actions**, crea:
   - `DOCKERHUB_USERNAME`
   - `DOCKERHUB_TOKEN` (access token de Docker Hub)
   - `AZURE_WEBAPP_PUBLISH_PROFILE` (contenido del XML)
3. Edita `.github/workflows/deploy.yml`: cambia `DOCKER_IMAGE_NAME` y `AZURE_WEBAPP_NAME`.

### 6. Validar automatización
1. Cambia algo visual en `app.py` (ej: `APP_VERSION = "v1.1"` o el texto del título).
2. ```bash
   git add .
   git commit -m "cambio visual"
   git push
   ```
3. GitHub → pestaña **Actions** → verificar que el workflow corra en verde ✅.
4. Refrescar la URL del Web App en Azure → confirmar el cambio reflejado.
5. Captura: workflow verde + cambio visible en la app, ambos con hora del sistema.
