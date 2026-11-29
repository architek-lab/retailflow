# RetailFlow – Containerised Retail Data Platform

## Project Overview

RetailFlow is a containerised data engineering project that demonstrates automated retail sales data ingestion and the difference between ephemeral and persistent PostgreSQL storage.

The application uses Python, Pandas, SQLAlchemy, Docker, Docker Compose and Linux cron.

## Architecture

The project consists of three containers:

1. **Ephemeral PostgreSQL:** Stores data using temporary storage. Data is lost when the container restarts.
2. **Persistent PostgreSQL:** Stores data using a Docker named volume, allowing data to survive container removal and recreation.
3. **Python Ingestion:** Reads sales data from a CSV file and loads it into both PostgreSQL databases.

## Technologies

- Python
- Pandas
- SQLAlchemy
- PostgreSQL 16
- Docker
- Docker Compose
- Linux cron



## How It Works

1. Python reads the sales CSV file using Pandas.
2. SQLAlchemy connects to both PostgreSQL containers.
3. The sales records are loaded into a table named `sales`.
4. Linux cron schedules the ingestion script to run every hour.
5. Docker Compose manages all three containers.

## Running the Project

Start the PostgreSQL databases:

```bash
docker compose up -d ephemeral-db persistent-db
```

Start the ingestion application:

```bash
docker compose up -d ingestion
```

Check container status:

```bash
docker compose ps
```

View ingestion logs:

```bash
docker compose logs ingestion
```

## Storage Demonstration

The project demonstrates two storage behaviours:

**Ephemeral storage**

The PostgreSQL database uses temporary storage. Its data is lost when the container restarts.

**Persistent storage**

The PostgreSQL database uses a Docker named volume called `retailflow_data`. Its data survives container removal and recreation.

## Data Validation

The sales table can be checked using:

```bash
docker compose exec persistent-db psql -U retailuser -d retailflow -c "SELECT COUNT(*) FROM sales;"
```

The initial dataset contains eight sales records.

## Automation

Linux cron is configured to execute the Python ingestion script every hour.

```cron
0 * * * * root cd /app && /usr/local/bin/python /app/ingest.py >> /proc/1/fd/1 2>&1
```

## Project Outcome

RetailFlow demonstrates containerised database infrastructure, automated Python ingestion, Docker volume persistence and the behaviour of temporary versus persistent database storage.# retailflow
# retailflow
