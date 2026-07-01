"""
App mínima de demostración para Cloud-Native CI/CD.
Solo Streamlit + Docker + Azure Web App for Containers + GitHub Actions.
No requiere APIs externas ni base de datos.
"""

import datetime
import platform

import streamlit as st

st.set_page_config(page_title="EF-HPC Demo", page_icon="☁️", layout="centered")

# -----------------------------------------------------------------------------
# Cambia este texto/version para generar el "cambio visual" del punto de
# validación de GitHub Actions (3p).
# -----------------------------------------------------------------------------
APP_VERSION = "v1.0"

st.title("☁️ EF-HPC — Demo de Despliegue Cloud-Native")
st.subheader(f"Versión de la app: {APP_VERSION}")

st.write(
    """
    Esta aplicación demuestra el flujo completo de:
    - Contenerización con **Docker**
    - Repositorio público en **GitHub**
    - Despliegue en **Azure Web App for Containers**
    - Automatización de despliegue con **GitHub Actions**
    """
)

st.info(f"🕒 Hora del sistema (servidor): {datetime.datetime.now()}")
st.write(f"🖥️ Host: {platform.node()} | Python: {platform.python_version()}")

st.divider()
st.caption("Apellidos y Nombres: <completar>")
