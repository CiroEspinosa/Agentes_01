# Proyecto de Agentes Distribuidos

Este proyecto implementa un sistema distribuido basado en **agentes RACI** que interactúan entre sí utilizando microservicios. El sistema está diseñado para la generación, procesamiento y distribución de archivos, gestionado por **FastAPI** en el backend y **Streamlit** en el frontend.


## Agentes RACI

- **User Proxy**: El agente con el que interactúa el usuario.
- **Assistant**: Agente principal que coordina las solicitudes.
- **Agentes especializados**: Realizan tareas específicas como la generación de archivos en PDF y Excel.

## ¿Qué hace actualmente?

- Comunicación entre microservicios usando **Kafka** y **Zookeeper**.
- Generación automática y procesamiento de archivos.
- Interfaz de usuario en **Streamlit**.
- Backend con **FastAPI**.

## Tecnologías

- **Python**
- **FastAPI**
- **Streamlit**
- **Docker**
- **Kafka**, **Zookeeper**
## Installation

> **Note:** The project was originally developed using **WSL2 on Windows** and **Docker Compose**. Running directly on Windows without WSL2 may work if Docker Desktop is properly configured, but WSL2 is recommended for full compatibility.

### Start WSL2 (if on Windows)
Make sure your Linux distribution is running and Docker is installed inside WSL2.

### Clone the repository
```bash
git clone https://github.com/CiroEspinosa/Agentes_01.git
cd Agentes_01
```
### Build and run the system using Docker Compose
```bash
docker-compose up --build
```
### Access the services
* Streamlit frontend: http://localhost:8501
* FastAPI backend: http://localhost:8000
