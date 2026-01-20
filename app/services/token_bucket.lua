-- Fixed Window Rate Limiter (CORRECT)

-- KEYS[1] = ratelimit key
-- ARGV[1] = max_requests
-- ARGV[2] = window_seconds

local key = KEYS[1]
local max_requests = tonumber(ARGV[1])
local window = tonumber(ARGV[2])

local current = redis.call("GET", key)

-- First request in window
if not current then
  redis.call("SET", key, 1, "EX", window)
  return {1, max_requests - 1, window}
end

current = tonumber(current)

-- Allow request
if current < max_requests then
  redis.call("INCR", key)
  local remaining = max_requests - (current + 1)
  return {1, remaining, redis.call("TTL", key)}
end

-- Deny request
return {0, 0, redis.call("TTL", key)}
