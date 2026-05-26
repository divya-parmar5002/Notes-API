# Notes API

A simple backend Notes API built using FastAPI, SQLAlchemy ORM, and SQLite following clean backend architecture principles.

---

# Features

- Create Notes
- Read Notes
- Update Notes
- Delete Notes
- SQLite Database Integration
- SQLAlchemy ORM
- Pydantic Validation
- Dependency Injection
- Service Layer Architecture
- Swagger API Documentation

---

# Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

---

# Project Structure

```text
notes_api/
│
├── main.py
│
├── database/
│   └── connection.py
│
├── models/
│   └── note_model.py
│
├── schemas/
│   └── note_schema.py
│
├── routes/
│   └── note_routes.py
│
├── services/
│   └── note_service.py
│
├── dependencies/
│   └── database.py
│
├── requirements.txt
│
└── .gitignore
```

---

# Installation

## Clone Repository

```bash
git clone <your-github-repo-link>
```

---

## Navigate To Project

```bash
cd Notes_API
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Server

```bash
uvicorn main:app --reload
```

Server runs on:

```text
http://127.0.0.1:8000
```

---

# Swagger Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Example Request

## POST /notes/

```json
{
  "title": "FastAPI",
  "content": "Learning SQLAlchemy ORM"
}
```

---

# Example Response

```json
{
  "id": 1,
  "title": "FastAPI",
  "content": "Learning SQLAlchemy ORM"
}
```

---

# Concepts Learned

- CRUD APIs
- FastAPI Routing
- SQLAlchemy ORM
- SQLite Integration
- Dependency Injection
- Service Layer Pattern
- Pydantic Validation
- Database Sessions
- Clean Backend Architecture

---

# Future Improvements

- Authentication & JWT
- PostgreSQL Integration
- Async Support
- Docker Deployment
- Pagination & Filtering

---

# Author

Backend learning project built to understand FastAPI, ORM, Database Integration, and Clean Architecture.