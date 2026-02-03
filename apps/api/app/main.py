from fastapi import FastAPI

from .routers import health

app = FastAPI(title="Smart Finance AI API")

app.include_router(health.router, tags=["health"])
