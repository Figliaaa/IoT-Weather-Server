from fastapi import APIRouter
from models import Weather
from database import db

router = APIRouter(prefix="/api/weather", tags=["Weather"])

@router.post("/")
def add_weather(data: Weather):
    result = db.weather.insert_one(data.dict())
    return {"message": "Data cuaca berhasil disimpan", "id": str(result.inserted_id)}

@router.get("/")
def get_all_weather():
    data = list(db.weather.find({}, {"_id": 0}))
    return data
