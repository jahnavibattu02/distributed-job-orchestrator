from sqlalchemy import Column, String, JSON, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Task(Base):
    __tablename__ = "tasks"

    task_id = Column(String, primary_key=True, index=True)
    task_name = Column(String(100), nullable=False)
    payload = Column(JSON, nullable=False)

    status = Column(String(20), nullable=False, default="PENDING")
    result = Column(JSON, nullable=True)
    error = Column(String, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        onupdate=func.now()
    )