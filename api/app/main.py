from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import health, auth, projects, trends, analysis, competitor, strategy, dashboard
from .db.db import ensure_indexes
from .services.scheduler import start_scheduler
import asyncio

def create_app():
    app = FastAPI(title="AI Content Strategy Engine", version="1.0.0")
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
    app.include_router(health.router, prefix="/health", tags=["health"])
    app.include_router(auth.router, prefix="/auth", tags=["auth"])
    app.include_router(projects.router, prefix="/projects", tags=["projects"])
    app.include_router(trends.router, prefix="/trends", tags=["trends"])
    app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
    app.include_router(competitor.router, prefix="/competitor", tags=["competitor"])
    app.include_router(strategy.router, prefix="/strategy", tags=["strategy"])
    app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])

    @app.on_event("startup")
    async def on_startup():
        await ensure_indexes()
        start_scheduler()

    return app

app = create_app()
