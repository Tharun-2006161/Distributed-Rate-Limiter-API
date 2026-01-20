import os
from fastapi import FastAPI
from app.api.ratelimit import router as ratelimit_router

app = FastAPI(
    title="Distributed Rate Limiter",
    version="1.0.0"
)

app.include_router(ratelimit_router, prefix="/api/v1")

@app.get("/health")
async def health():
    return {"status": "healthy"}
