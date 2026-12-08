FROM python:3.14-slim

WORKDIR /app

ENV PYTHONPATH=/app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .
COPY api ./api
COPY cache ./cache
COPY core ./core
COPY db ./db
COPY models ./models
COPY repositories ./repositories
COPY schemas ./schemas
COPY services ./services

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]