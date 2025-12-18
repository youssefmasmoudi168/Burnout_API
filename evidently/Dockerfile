FROM python:3.10-slim

WORKDIR /app

RUN pip install \
    numpy==1.26.4 \
    pydantic==1.10.12 \
    evidently==0.4.14 \
    pandas

COPY run_evidently.py .

CMD ["python", "run_evidently.py"]
