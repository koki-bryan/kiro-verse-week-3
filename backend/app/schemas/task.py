"""Pydantic schemas for Task endpoints."""

from datetime import datetime, timedelta
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from app.models.task import TaskMode, TaskStatus


class TaskBase(BaseModel):
    """Base task schema."""

    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    mode: TaskMode = Field(default=TaskMode.CLASSIC)


class TaskCreate(TaskBase):
    """Schema for creating a task."""

    planned_duration: Optional[float] = Field(
        None, description="Planned duration in seconds (only for timer mode)"
    )

    @field_validator("planned_duration")
    @classmethod
    def validate_planned_duration(cls, v: Optional[float], info) -> Optional[float]:
        """Validate that planned_duration is provided for timer mode."""
        mode = info.data.get("mode")
        if mode == TaskMode.TIMER and v is None:
            raise ValueError("planned_duration is required for timer mode")
        if v is not None and v <= 0:
            raise ValueError("planned_duration must be positive")
        return v


class TaskUpdate(BaseModel):
    """Schema for updating a task."""

    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    status: Optional[TaskStatus] = None


class SessionInTask(BaseModel):
    """Schema for session included in task response."""

    id: int
    started_at: datetime
    ended_at: Optional[datetime]
    is_overtime: bool
    duration: Optional[float] = Field(
        None, description="Duration in seconds (null if session is active)"
    )

    model_config = {"from_attributes": True}


class TaskResponse(BaseModel):
    """Schema for task response."""

    id: int
    title: str
    description: Optional[str]
    mode: TaskMode
    status: TaskStatus
    planned_duration: Optional[float] = Field(
        None, description="Planned duration in seconds"
    )
    created_at: datetime
    completed_at: Optional[datetime]
    sessions: list[SessionInTask] = []
    total_time: float = Field(
        ..., description="Total time spent on task in seconds"
    )

    model_config = {"from_attributes": True}


class TaskListResponse(BaseModel):
    """Schema for task list response (without sessions)."""

    id: int
    title: str
    description: Optional[str]
    mode: TaskMode
    status: TaskStatus
    planned_duration: Optional[float] = Field(
        None, description="Planned duration in seconds"
    )
    created_at: datetime
    completed_at: Optional[datetime]
    total_time: float = Field(
        ..., description="Total time spent on task in seconds"
    )

    model_config = {"from_attributes": True}
