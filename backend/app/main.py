
from fastapi import FastAPI

app = FastAPI(
    title="AgriHarvest API",
    description="Agricultural Analytics and Crop Yield Prediction System",
    version="1.0.0"
)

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
        "application": "AgriHarvest"
    }