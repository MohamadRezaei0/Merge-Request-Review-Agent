FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY rbot.md .
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install -r requirements.txt && \
    pip install gunicorn

COPY app/ .

# Run the app with Gunicorn (adjust module:app to your actual entrypoint)
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app.api.main:app"]
