from fastapi import FastAPI

from app.api.routes.addition import router as addition_router

app = FastAPI(
    title="Addition API",
    description="A simple API that adds two numbers.",
    version="1.0.0",
)

app.include_router(addition_router, prefix="/api/v1")
