# Running Log API

A REST API for logging and managing running activities. Built with FastAPI, SQLAlchemy, and SQLite.

## Requirements

- Python 3.10+
- [uv](https://github.com/astral-sh/uv)

## Setup

```bash
git clone https://github.com/tegarsosi/running-log-api
cd running-log-api
uv sync
```

## Run

```bash
uv run uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`  
Interactive docs at `http://localhost:8000/docs`

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/activities/` | List all activities |
| `GET` | `/activities/{id}` | Get a single activity |
| `POST` | `/activities/` | Log a new activity |
| `PUT` | `/activities/{id}` | Update an activity |
| `DELETE` | `/activities/{id}` | Delete an activity |

## Example Request

```bash
curl -X POST http://localhost:8000/activities/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Morning Run",
    "distance_km": 10.5,
    "duration_minutes": 52.3,
    "notes": "Felt strong on the last 3km"
  }'
```

## Example Response

```json
{
  "id": 1,
  "title": "Morning Run",
  "distance_km": 10.5,
  "duration_minutes": 52.3,
  "notes": "Felt strong on the last 3km",
  "created_at": "2026-04-14T08:00:00"
}
```

## Stack

- **FastAPI** — API framework
- **SQLAlchemy** — ORM
- **SQLite** — Database (dev only)
- **Pydantic** — Request/response validation
- **uv** — Dependency management