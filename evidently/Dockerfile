FROM python:3.10-slim

WORKDIR /app

RUN pip install evidently pandas

COPY run_evidently.py .

CMD ["python", "run_evidently.py"]
