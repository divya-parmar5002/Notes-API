Notes API

A professional backend Notes API built using FastAPI, SQLAlchemy, and SQLite following clean backend architecture principles such as Dependency Injection and Service Layer Pattern.

Features
Create Notes
Read Notes
Update Notes
Delete Notes
Request & Response Validation using Pydantic
SQLite Database Integration
SQLAlchemy ORM
Dependency Injection using Depends()
Service Layer Architecture
Clean Modular Folder Structure
Automatic Swagger API Documentation
Tech Stack
Python
FastAPI
SQLAlchemy ORM
SQLite
Pydantic
Uvicorn
Project Structure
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
Architecture Overview

This project follows layered backend architecture:

Client Request
      ↓
Routes Layer
      ↓
Pydantic Validation
      ↓
Dependency Injection
      ↓
Service Layer
      ↓
SQLAlchemy ORM
      ↓
SQLite Database
Key Concepts Implemented
FastAPI Routing
APIRouter
HTTP Methods
Status Codes
Request Handling
Pydantic Schemas
Request Validation
Response Models
Type Safety
from_attributes=True
SQLAlchemy ORM
ORM Models
Database Sessions
Table Creation
CRUD Operations
Dependency Injection
Reusable Database Session
Depends(get_db)
Automatic Session Cleanup
Service Layer
Business Logic Separation
Clean Architecture
Reusable Database Operations
Installation & Setup
1. Clone Repository
git clone <your-github-repo-link>
2. Navigate Into Project
cd Notes_API
3. Create Virtual Environment
Windows
python -m venv venv
4. Activate Virtual Environment
Windows
venv\Scripts\activate
5. Install Dependencies
pip install -r requirements.txt
Run The Server
uvicorn main:app --reload

Server runs on:

http://127.0.0.1:8000
Swagger Documentation

FastAPI automatically generates interactive API documentation.

Open:

http://127.0.0.1:8000/docs
Example Request
Create Note
POST /notes/
{
  "title": "FastAPI",
  "content": "Learning SQLAlchemy ORM"
}
Example Response
{
  "id": 1,
  "title": "FastAPI",
  "content": "Learning SQLAlchemy ORM"
}
Database

This project uses SQLite database:

notes.db

Tables are automatically created using:

Base.metadata.create_all(bind=engine)
Concepts Learned From This Project
CRUD API Development
Backend Architecture
SQL vs ORM
SQLAlchemy ORM
SQLite Integration
Dependency Injection
Session Management
Service Layer Pattern
Request/Response Validation
API Documentation
Modular Backend Design
Future Improvements
User Authentication (JWT)
PostgreSQL Integration
Async Database Support
Alembic Migrations
Docker Support
Search & Filtering
Pagination
Role-Based Access Control
Author

Developed as a backend learning project to deeply understand:

FastAPI
Database Integration
ORM Concepts
Clean Backend Architecture
Dependency Injection
Professional API Design