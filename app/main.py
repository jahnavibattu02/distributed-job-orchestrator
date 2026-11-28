from app.database import engine, Base
from app import db_models

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from uuid import uuid4

from app.models import TaskRequest, TaskResponse
from app.database import engine, Base, get_db
from app import db_models
from app.tasks import process_task

from fastapi import FastAPI, HTTPException
from uuid import uuid4
from app.models import TaskRequest, TaskResponse
from app.tasks import process_task
from app.celery_app import celery_app
from app.monitoring import get_task_statistics

Base.metadata.create_all(bind=engine)

# Create our FastAPI application
app = FastAPI(
    title="Distributed Task Processing System",
    description="Our first backend application",
    version="1.0.0"
)


@app.post("/tasks", response_model=TaskResponse)
def create_task(
    request: TaskRequest,
    db: Session = Depends(get_db)
):
    task_id = str(uuid4())

    # Save task in PostgreSQL
    new_task = db_models.Task(
        task_id=task_id,
        task_name=request.task_name,
        payload=request.payload,
        status="PENDING"
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    # Send task to Celery worker
    try:
        process_task.apply_async(
            args=[request.task_name, request.payload],
            task_id=task_id
        )
    except Exception as exc:
        new_task.status = "FAILURE"
        new_task.error = str(exc)
        db.commit()

        raise HTTPException(
            status_code=503,
            detail="Task could not be queued"
        )

    return {
        "task_id": task_id,
        "task_name": request.task_name,
        "status": "PENDING",
        "message": "Task saved and submitted successfully"
    }


@app.get("/tasks/{task_id}")
def get_task(
    task_id: str,
    db: Session = Depends(get_db)
):
    task = db.query(db_models.Task).filter(
        db_models.Task.task_id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "task_id": task.task_id,
        "task_name": task.task_name,
        "payload": task.payload,
        "status": task.status,
        "result": task.result,
        "error": task.error,
        "created_at": task.created_at
    }

@app.get("/monitoring")
def monitoring(db: Session = Depends(get_db)):
    return get_task_statistics(db)

@app.get("/")
def home():
    return {
        "message": "Welcome to our Distributed Task Processing System",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "task-processing"
    }


@app.get("/about")
def about():
    return {
        "project": "Distributed Task Processing System",
        "description": "A distributed background task processing application",
        "version": "1.0.0"
    }