"""FastAPI application entry point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import engine

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup and shutdown events."""
    # Startup: create tables if they don't exist (for development)
    # In production, use Alembic migrations instead
    yield
    # Shutdown: dispose of the engine
    await engine.dispose()


app = FastAPI(
    title=settings.app_name,
    description="A feature-rich to-do list API with three task modes: classic, stopwatch, and timer.",
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Welcome to the Todo API", "docs": "/docs"}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


# Include routers (will be added after implementing them)
# from app.routers import tasks, sessions
# app.include_router(tasks.router)
# app.include_router(sessions.router)
