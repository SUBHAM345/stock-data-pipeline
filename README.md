# Stock Data Pipeline with Airflow

## Overview
Automated pipeline to fetch stock market data from Alpha Vantage API and store in PostgreSQL using Apache Airflow.

## Prerequisites
- Docker Desktop installed and running
- Alpha Vantage API key (free)

## Setup Instructions

### 1. Configure Environment Variables
Edit `.env` file and add your Alpha Vantage API key:
```
ALPHA_VANTAGE_API_KEY= Z6I5LDVYEV9G9J6I
```

### 2. Create DAGs Folder
```bash
mkdir dags
```

### 3. Move DAG File
Move `dag_stock.py` into the `dags` folder.

### 4. Build and Run
```bash
docker-compose up -d
```

### 5. Access Airflow UI
- Open browser: http://localhost:8080
- Username: `admin`
- Password: `admin`

### 6. Activate DAG
- Find `stock_data_pipeline` in the UI
- Toggle the switch to ON
- Click "Trigger DAG" to run manually

## Features
- Daily automated data fetching
- Error handling and retries
- Duplicate prevention
- PostgreSQL storage

## Troubleshooting
- If containers fail, run: `docker-compose down -v` then `docker-compose up -d`
- Check logs: `docker-compose logs -f`

## Stop Pipeline
```bash
docker-compose down
```