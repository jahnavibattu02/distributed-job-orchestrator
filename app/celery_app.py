import os
from celery import Celery

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379"
)

celery_app = Celery(
    "task_processing",
    broker=f"{REDIS_URL}/0",
    backend=f"{REDIS_URL}/1",
    include=["app.tasks"]
)

celery_app.conf.update(
    task_track_started=True,
    result_expires=3600
)