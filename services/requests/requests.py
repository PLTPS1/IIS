import httpx
import random
import time


url = "http://ml_service:8000/api/prediction"

item_id = 1

while True:

    vehicle_type = random.choice(["AUT", "MOT"])
    age = random.randint(1, 13)

    if vehicle_type == "AUT":

        car_name = random.choice([
            "ritz", "sx4", "ciaz", "wagon r",
            "swift", "verna", "city", "brio",
            "amaze", "jazz"
        ])

        original_price = round(random.uniform(3, 20), 2)
        fuel_type = random.choice(["P", "D"])
        selling_type = random.choice(["D", "I"])
        transmission = random.choice(["M", "A"])

        annual_mileage = random.randint(3000, 16000)

    else:

        car_name = random.choice([
            "Activa 3g", "Activa 4g"
        ])

        original_price = round(random.uniform(0.5, 1.5), 2)
        fuel_type = "P"
        selling_type = "I"
        transmission = "A"

        annual_mileage = random.randint(1000, 9000)

    driven_kms = annual_mileage * age

    data = {
        "original_price": original_price,
        "Driven_kms": driven_kms,
        "age": age,
        "annual_mileage": annual_mileage,
        "Car_Name": car_name,
        "Fuel_Type": fuel_type,
        "Selling_type": selling_type,
        "Transmission": transmission,
        "type": vehicle_type
    }

    try:
        response = httpx.post(
            url,
            params={"item_id": item_id},
            json=data
        )

        print("Номер запроса:", item_id)
        print("Отправленные данные:", data)
        print("Код ответа:", response.status_code)
        print("Ответ сервиса:", response.text)
        print()

    except httpx.RequestError as error:
        print("Ошибка подключения:", error)

    item_id += 1

    time.sleep(random.uniform(0, 5))