from fastapi import FastAPI
from pydantic import BaseModel

from api_handler import FastAPIHandler

class Vehicle(BaseModel):
    Car_Name: str
    original_price: float
    Driven_kms: int
    Fuel_Type: str
    Selling_type: str
    Transmission: str
    type: str
    age: int
    annual_mileage: float

app = FastAPI()
handler = FastAPIHandler()
@app.get("/")
def root():
    return {"Hello": "World"}
@app.post("/api/prediction")
def prediction(item_id: int, vehicle: Vehicle):
    data = vehicle.model_dump()
    predict = handler.predict(data)
    return {
        "item_id": item_id,
        "predict": predict
    }

