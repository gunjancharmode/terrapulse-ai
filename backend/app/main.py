from fastapi import FastAPI
from backend.app.routers.health import router as health_router
from backend.app.routers.weather import router as weather_router

app = FastAPI(
    title="TerraPulse AI",
    description="AI-powered Earth and Environmental Intelligence Platform",
    version="0.1.0"
)

app.include_router(health_router)
app.include_router(weather_router)


@app.get("/")
def home():
    return {
        "project": "TerraPulse AI",
        "status": "running",
        "message": "Earth intelligence begins here!"
    }

    


    