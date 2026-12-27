FROM python:3.14-slim
WORKDIR /requests
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY requests.py .
CMD ["python", "-u", "requests.py"]

# docker build -t car-requests:1 .
# docker run --rm --network services_default car-requests:1