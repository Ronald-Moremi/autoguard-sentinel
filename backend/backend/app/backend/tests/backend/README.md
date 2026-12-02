# AutoGuard Sentinel — Backend

## Overview

The AutoGuard Sentinel backend provides the server-side foundation for the intelligent transportation and fleet-management ecosystem.

It will progressively support vehicle intelligence, driver intelligence, fleet intelligence, passenger intelligence, SafeSignal and PassengerWell.

## Technology

- Python
- FastAPI
- Uvicorn
- Pytest
- PostgreSQL (planned integration)

## Project Structure

```text
backend/
├── app/
│   ├── main.py
│   ├── core/
│   ├── api/
│   ├── models/
│   ├── schemas/
│   └── services/
│
├── tests/
└── requirements.txt
```

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

From the backend directory:

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the server is running:

- Root: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/api/v1/health
- Interactive API documentation: http://127.0.0.1:8000/docs

## Run tests

```bash
python -m pytest
```

## Development Status

The backend currently contains the initial application entry point and health-check functionality.

Vehicle, driver, fleet, passenger, incident and smart-seat functionality will be introduced through subsequent development milestones.
