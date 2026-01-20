## Quick Verification

1. Start system:
docker-compose up --build -d

2. Send 4 requests quickly using same client_id:

Expected:
2 → 1 → 0 → 429

3. Redis key exists only during window_seconds and auto-expires.
