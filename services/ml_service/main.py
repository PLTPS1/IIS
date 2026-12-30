from fastapi import FastAPI, Request, Response, HTTPException
from pydantic import BaseModel
from api_handler import FastAPIHandler

from prometheus_client import Counter, Histogram
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST


# Структура входных данных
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


# Гистограмма предсказанных цен
prediction_price = Histogram(
    "prediction_price",
    "Distribution of predicted vehicle prices",
    buckets=(0.5, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 25, 30, 35)
)


# Счётчик запросов
http_requests = Counter(
    "http_requests_total",
    "Total number of HTTP requests"
)


# Счётчик ошибок
http_errors = Counter(
    "http_errors_total",
    "Total number of HTTP errors",
    ["status"]
)

http_errors.labels(status="4xx")
http_errors.labels(status="5xx")


# Подсчёт запросов и ошибок
@app.middleware("http")
async def count_requests(request: Request, call_next):

    if request.url.path == "/metrics":
        return await call_next(request)

    http_requests.inc()

    try:
        response = await call_next(request)

    except Exception:
        http_errors.labels(status="5xx").inc()
        raise

    if 400 <= response.status_code < 500:
        http_errors.labels(status="4xx").inc()

    elif 500 <= response.status_code < 600:
        http_errors.labels(status="5xx").inc()

    return response


# Эндпоинт получения метрик
@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


# Проверка работоспособности сервиса
@app.get("/")
def root():
    return {"Hello": "World"}


# Предсказание стоимости транспортного средства
@app.post("/api/prediction")
def prediction(item_id: int, vehicle: Vehicle):

    data = vehicle.model_dump()

    predict = handler.predict(data)

    prediction_price.observe(predict)

    return {
        "item_id": item_id,
        "predict": predict
    }

# Тестовая генерация серверной ошибки
@app.get("/test_error")
def test_error():
    raise HTTPException(status_code=500, detail="Test server error")