from fastapi import APIRouter, HTTPException, status
from app.models.schemas import RateLimitRequest, RateLimitResponse
from app.services.limiter import check_rate_limit

router = APIRouter()

@router.post("/ratelimit", response_model=RateLimitResponse)
async def rate_limit_check(request: RateLimitRequest):

    allowed, remaining, retry_after = check_rate_limit(
        request.client_id,
        request.max_requests_per_window,
        request.window_seconds
    )

    if allowed:
        return RateLimitResponse(
            status="ALLOWED",
            remaining_requests=remaining,
            reset_time_seconds=retry_after
        )

    raise HTTPException(
        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
        detail={
            "status": "DENIED",
            "retry_after_seconds": retry_after
        }
    )
