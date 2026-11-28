from sqlalchemy.orm import Session
from sqlalchemy import func

from app.db_models import Task


def get_task_statistics(db: Session):

    total_tasks = db.query(Task).count()

    status_counts = (
        db.query(Task.status, func.count(Task.task_id))
        .group_by(Task.status)
        .all()
    )

    statistics = {
        "total_tasks": total_tasks,
        "statuses": {
            status: count
            for status, count in status_counts
        }
    }

    return statistics