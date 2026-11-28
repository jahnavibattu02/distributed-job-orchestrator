import time

from app.celery_app import celery_app
from app.database import SessionLocal
from app.db_models import Task
import logging



@celery_app.task
def add_numbers(a: int, b: int):
    return a + b


@celery_app.task(
    bind=True,
    max_retries=3,
    default_retry_delay=5
)
def process_task(self, task_name: str, payload: dict):

    db = SessionLocal()

    try:
        task = db.query(Task).filter(
            Task.task_id == self.request.id
        ).first()

        if task:
            task.status = "STARTED"
            db.commit()

        time.sleep(10)

        result = {
            "task_name": task_name,
            "received_payload": payload,
            "message": "Task processed successfully"
        }

        if task:
            task.status = "SUCCESS"
            task.result = result
            task.error = None
            db.commit()

        return result

    except Exception as exc:
        db.rollback()

        if self.request.retries < self.max_retries:
            raise self.retry(exc=exc)

        task = db.query(Task).filter(
            Task.task_id == self.request.id
        ).first()

        if task:
            task.status = "FAILURE"
            task.error = str(exc)
            db.commit()

        raise

    finally:
        db.close()


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
