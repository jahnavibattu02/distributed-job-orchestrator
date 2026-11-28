# Distributed Job Orchestration Platform

A distributed background task processing system built with **FastAPI, Celery, Redis, PostgreSQL, and Docker**. The platform accepts tasks through REST APIs, queues them for asynchronous execution, persists task information, and provides endpoints to monitor task status and execution statistics.

## Architecture

```mermaid
flowchart TD
    Client[API Client] --> API[FastAPI]
    API --> DB[(PostgreSQL)]
    API --> Redis[(Redis Message Broker)]
    Redis --> Worker[Celery Worker]
    Worker --> DB
    Worker --> Backend[(Redis Result Backend)]
    API --> Monitor[Monitoring Endpoint]
```

## Key Features

- REST API for submitting and retrieving background tasks.
- Asynchronous task execution using Celery workers.
- Redis as the message broker and result backend.
- PostgreSQL for persistent task metadata and execution results.
- Task lifecycle tracking: PENDING, STARTED, SUCCESS, and FAILURE.
- Task monitoring endpoint with execution statistics.
- Input validation using Pydantic.
- Retry configuration for task execution.
- Docker Compose orchestration for application services.
- Automated API tests using Pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API framework |
| Celery | Distributed background task execution |
| Redis | Message broker and result backend |
| PostgreSQL | Persistent data storage |
| SQLAlchemy | Database ORM |
| Pydantic | Request validation |
| Docker | Containerization |
| Docker Compose | Multi-service orchestration |
| Pytest | Automated testing |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Application health check |
| GET | `/about` | Application information |
| POST | `/tasks` | Submit a background task |
| GET | `/tasks/{task_id}` | Retrieve task details and status |
| GET | `/monitoring` | View task execution statistics |

Interactive API documentation is available at:

`http://localhost:8000/docs`

## Project Structure

```text
distributed_task_processing/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── celery_app.py
│   ├── tasks.py
│   ├── database.py
│   ├── db_models.py
│   └── monitoring.py
│
├── tests/
│   └── test_api.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- Docker Desktop
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/jahnavibattu02/distributed-job-orchestrator.git
cd distributed-job-orchestrator
```

### 2. Start the services

```bash
docker compose up --build -d
```

This starts the FastAPI application, Celery worker, Redis, and PostgreSQL.

### 3. Access the API

Open:

`http://localhost:8000/docs`

### 4. Submit a task

Example request:

```json
{
  "task_name": "sample_task",
  "payload": {
    "message": "Hello from the distributed task system"
  }
}
```

Send this JSON to `POST /tasks`.

The API returns a task ID that can be used to retrieve execution information through `GET /tasks/{task_id}`.

### 5. Run automated tests

For local testing, ensure the required services are running and your Python dependencies are installed.

```bash
python -m pytest -v
```

### 6. Stop the services

```bash
docker compose down
```

To remove the PostgreSQL data volume as well:

```bash
docker compose down -v
```

**Warning:** The `-v` option deletes the persisted database volume.

## Task Processing Workflow

1. A client submits a task through the FastAPI endpoint.
2. FastAPI validates the request using Pydantic.
3. Task metadata is stored in PostgreSQL.
4. Celery receives the task through Redis.
5. A Celery worker executes the task asynchronously.
6. Task status and execution results are updated in PostgreSQL.
7. Clients retrieve task information through the API.

## Future Improvements

- Add authentication and authorization.
- Implement task prioritization.
- Add worker autoscaling.
- Introduce structured logging and distributed tracing.
- Add integration and failure-recovery tests.
- Implement a dashboard for real-time task monitoring.

---

**Project:** Distributed Job Orchestration Platform  
**Author:** Jahnavi Battu  
**GitHub:** [jahnavibattu02](https://github.com/jahnavibattu02)
