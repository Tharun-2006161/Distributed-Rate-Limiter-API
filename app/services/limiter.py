from app.services.redis_client import redis_client

# ✅ Load Lua script ONCE
with open("app/services/token_bucket.lua", "r") as f:
    LUA_SCRIPT = f.read()

# ✅ Register Lua script with Redis
lua = redis_client.register_script(LUA_SCRIPT)


def check_rate_limit(client_id: str, max_requests: int, window_seconds: int):
    key = f"ratelimit:{client_id}"

    # Call Lua script
    result = lua(
        keys=[key],
        args=[max_requests, window_seconds]
    )

    allowed = int(result[0])
    remaining = int(result[1])
    reset = int(result[2])

    if allowed == 1:
        return True, remaining, reset
    else:
        return False, 0, reset
