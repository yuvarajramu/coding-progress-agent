from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field

Platform = Literal["leetcode", "codechef", "codeforces"]

class PlatformSnapshot(BaseModel):
    platform: Platform
    username: str
    total_solved: int | None = Field(default=None, ge=0)
    current_rating: float | None = None
    fetched_at: datetime
    data_status: Literal["verified", "partial", "unavailable"]
    source_note: str | None = None

class AcceptedProblem(BaseModel):
    platform: Platform
    problem_id: str = Field(min_length=1)
    accepted_at: datetime
