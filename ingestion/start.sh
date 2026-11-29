#!/bin/sh

set -e

echo "Starting RetailFlow..."

printenv | grep -E '^(DB_USER|DB_PASSWORD|DB_NAME)=' > /etc/retailflow.env

chmod 600 /etc/retailflow.env


python /app/ingestion.py

echo "Starting hourly cron..."

exec cron -f
