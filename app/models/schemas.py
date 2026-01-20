from pydantic import BaseModel, Field
from typing import Optional

class RateLimitRequest(BaseModel):
    client_id: str = Field(..., min_length=1)
    max_requests_per_window: int = Field(..., gt=0)
    window_seconds: int = Field(..., gt=0)

class RateLimitResponse(BaseModel):
    status: str
    remaining_requests: Optional[int] = None
    reset_time_seconds: Optional[int] = None
    retry_after_seconds: Optional[int] = None
