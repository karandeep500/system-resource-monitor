# System Resource Monitor API

A Python-based system monitoring service built with FastAPI.

## Features
- Real-time CPU, memory, and disk monitoring
- Process tracking
- High-CPU process detection
- Process termination
- Threshold-based alerts
- Structured logging
- OpenAPI documentation

## Tech Stack
- Python
- FastAPI
- psutil
- Uvicorn

## Run Locally

pip install -r requirements.txt
uvicorn app.main:app --reload

Visit: http://127.0.0.1:8000/docs