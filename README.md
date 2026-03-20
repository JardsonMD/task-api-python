# Task API — FastAPI + SQLite

A simple REST API for task management with full CRUD support.

## About

API built with FastAPI to create and manage tasks with a title and completion status (`done`). Tasks are stored in a local SQLite database.

## How to run

Install dependencies:
```bash
pip install -r requirements.txt
```

Start the server:
```bash
uvicorn main:app --reload
```

Access the Swagger UI to test the endpoints:
```
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| `POST` | `/tasks` | Create a new task |
| `GET` | `/tasks` | List all tasks |
| `GET` | `/tasks?done=true` | List completed tasks |
| `GET` | `/tasks?done=false` | List pending tasks |
| `PUT` | `/tasks/{id}` | Update a task's title and/or status |
| `DELETE` | `/tasks/{id}` | Delete a task by ID |

## Tech stack

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
---
*Projeto desenvolvido para fins de estudo.*