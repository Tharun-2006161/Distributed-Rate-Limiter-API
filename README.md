Distributed Rate Limiter Service
Overview

This project implements a distributed rate limiter API to protect backend services from excessive traffic.
The service is stateless and uses Redis as a shared store, allowing consistent rate limiting across multiple service instances.

Rate Limiting Algorithm

Fixed Window Rate Limiting

Each client_id has a request counter stored in Redis

Counter expires automatically after window_seconds

Redis Lua scripts ensure atomic increments and checks

Works correctly across multiple service instances

API Endpoint
POST /api/v1/ratelimit
Request Body
{
  "client_id": "string",
  "max_requests_per_window": 3,
  "window_seconds": 30
}

Allowed Response (200)
{
  "status": "ALLOWED",
  "remaining_requests": 2,
  "reset_time_seconds": 30
}

Denied Response (429)
{
  "status": "DENIED",
  "retry_after_seconds": 12
}

Health Check
GET /health

Run with Docker
Start services
docker-compose up --build -d


Starts:

Redis

Rate limiter instance 1 → port 8000

Rate limiter instance 2 → port 8001

Stop services
docker-compose down

Quick Test
curl -X POST http://localhost:8000/api/v1/ratelimit \
-H "Content-Type: application/json" \
-d '{"client_id":"demo","max_requests_per_window":3,"window_seconds":30}'


Expected behavior:

2 → 1 → 0 → 429 Too Many Requests


Test across ports 8000 and 8001 to verify distributed behavior.

Redis Behavior

Redis keys exist only during the active time window

Keys expire automatically after window_seconds

(empty array) after expiration is expected behavior

Architecture
Client → Rate Limiter (2 instances) → Redis