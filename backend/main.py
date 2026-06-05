from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from database.database_client import get_db
from api.v1.routes.health import router as health_router
from api.v1.routes.match import router as match_router

app = FastAPI(
    title="WORK360 Candidate Matcher",
    description="Backend API for matching candidates to job descriptions using Gemini and pgvector.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"]
)

app.include_router(health_router)
app.include_router(match_router)


@app.on_event("startup")
async def startup_event() -> None:
    logger.info("Starting WORK360 application")
    db = get_db()
    await db.init_pool()
    logger.info("Database connection pool initialized")


@app.on_event("shutdown")
async def shutdown_event() -> None:
    logger.info("Shutting down WORK360 application")
    db = get_db()
    await db.close_pool()
    logger.info("Database connection pool closed")
