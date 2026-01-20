import redis
import os

REDIS_HOST = os.environ["REDIS_HOST"]
REDIS_PORT = int(os.environ["REDIS_PORT"])

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)

# HARD FAIL if Redis is wrong
redis_client.ping()
print(f"CONNECTED TO REDIS AT {REDIS_HOST}:{REDIS_PORT}")
