from fastapi import FastAPI
from routes.weather_routes import router as weather_router

app = FastAPI(title="Server Cuaca")

app.include_router(weather_router)
