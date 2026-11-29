FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y cron && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY ingestion.py .
COPY crontab /etc/cron.d/retailflow-cron
COPY start.sh .

RUN chmod 0644 /etc/cron.d/retailflow-cron && \
    chmod +x /app/start.sh

CMD ["/app/start.sh"]
