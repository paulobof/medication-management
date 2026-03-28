"""MedControl — Household medication management application."""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.infrastructure.database.connection import create_tables
from app.infrastructure.scheduler.reminder_scheduler import start_scheduler, stop_scheduler
from app.presentation.routers import (
    locations,
    medications,
    pages,
    prescriptions,
    settings,
    stock,
    users,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown lifecycle."""
    create_tables()
    start_scheduler()
    yield
    stop_scheduler()


app = FastAPI(title="MedControl", lifespan=lifespan)

static_dir = Path(__file__).parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

app.include_router(pages.router)
app.include_router(users.router)
app.include_router(medications.router)
app.include_router(locations.router)
app.include_router(prescriptions.router)
app.include_router(stock.router)
app.include_router(settings.router)
