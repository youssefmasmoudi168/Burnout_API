FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src src
COPY config config
COPY models models

RUN mkdir -p data/inference

ENV PYTHONPATH=/app

CMD ["python", "src/api/app.py"]
