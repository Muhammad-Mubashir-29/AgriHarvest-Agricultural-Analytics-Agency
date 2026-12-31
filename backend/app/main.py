
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.database.mongodb import (
    connect_to_mongo,
    close_mongo_connection
)
from app.routers import regions


@asynccontextmanager
async def lifespan(app: FastAPI):

    connect_to_mongo()

    yield

    close_mongo_connection()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Agricultural Analytics and Crop Yield Prediction System",
    lifespan=lifespan
)


app.include_router(regions.router)


@app.get("/")
def home():

    return {
        "message": "Welcome to AgriHarvest API",
        "status": "Running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }
