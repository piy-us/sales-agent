from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.cosmos import (
    connect_to_cosmos,
    close_cosmos_connection,
)
from app.api.routes.chat import router as chat_router
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await connect_to_cosmos()
    yield
    # Shutdown
    await close_cosmos_connection()


app = FastAPI(
    title="GitLab Sales Assistant API",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_ORIGIN],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
