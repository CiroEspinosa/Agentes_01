# Distributed Agents Project

This project implements a distributed system based on RACI agents that interact with each other using microservices. The system is designed for file generation, processing, and distribution, managed by FastAPI on the backend and Streamlit on the frontend.


## RACI Agents

- **User Proxy**: The agent the user interacts with.
- **Assistant**: Main agent that coordinates requests.
- **Agentes especializados**: Perform specific tasks, such as generating PDF and Excel files.

## Current Functionality

- Microservices communication using Kafka and Zookeeper.
- Automatic file generation and processing.
- User interface with Streamlit.
- Backend with FastAPI.

## Technologies

- **Python**
- **FastAPI**
- **Streamlit**
- **Docker**
- **Kafka**, **Zookeeper**
- 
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
