import time
from app.services.limiter import TokenBucketLimiter

def test_token_bucket_allows_requests():
    limiter = TokenBucketLimiter()

    allowed, remaining, _ = limiter.check_and_update("user1", 5, 10)
    assert allowed is True
    assert remaining == 4

def test_token_bucket_denies_when_empty():
    limiter = TokenBucketLimiter()

    for _ in range(5):
        limiter.check_and_update("user1", 5, 10)

    allowed, _, retry = limiter.check_and_update("user1", 5, 10)
    assert allowed is False
    assert retry > 0

def test_token_bucket_refills():
    limiter = TokenBucketLimiter()

    for _ in range(5):
        limiter.check_and_update("user1", 5, 5)

    time.sleep(2)

    allowed, remaining, _ = limiter.check_and_update("user1", 5, 5)
    assert allowed is True
