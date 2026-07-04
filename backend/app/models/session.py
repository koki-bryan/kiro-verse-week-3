"""SQLAlchemy Session model."""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.task import Task


class Session(Base):
    """Session database model for tracking time spent on tasks."""

    __tablename__ = "sessions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    task_id: Mapped[int] = mapped_column(
        ForeignKey("tasks.id", ondelete="CASCADE"), nullable=False, index=True
    )
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )  # NULL means session is currently active
    is_overtime: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )  # True if timer exceeded planned_duration

    # Relationship to task
    task: Mapped["Task"] = relationship("Task", back_populates="sessions")

    def __repr__(self) -> str:
        return f"<Session(id={self.id}, task_id={self.task_id}, started_at={self.started_at}, ended_at={self.ended_at})>"
