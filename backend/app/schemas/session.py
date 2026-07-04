"""Pydantic schemas for Session endpoints."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class SessionStartResponse(BaseModel):
    """Schema for session start response."""

    id: int
    task_id: int
    started_at: datetime
    ended_at: Optional[datetime] = None
    is_overtime: bool = False

    model_config = {"from_attributes": True}


class SessionEndResponse(BaseModel):
    """Schema for session end response."""

    id: int
    task_id: int
    started_at: datetime
    ended_at: datetime
    is_overtime: bool
    duration: float = Field(..., description="Duration in seconds")

    model_config = {"from_attributes": True}
