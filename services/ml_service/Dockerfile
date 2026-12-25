FROM python:3.14-slim
COPY . /ml_service
VOLUME ["/models"]
WORKDIR /ml_service
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# docker build -t car-price-prediction:1 .
# sudo docker run -d --name car-price-service -p 127.0.0.1:8000:8000 -v "$(pwd)/../models:/models:ro" car-price-prediction:1