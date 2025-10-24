from pydantic import BaseModel
from datetime import datetime

class Weather(BaseModel):
    temperature: float
    humidity: float
    light: float
    pressure: float
    rainfall: float
    createdAt: datetime = datetime.now()
