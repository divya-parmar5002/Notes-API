from fastapi import FastAPI
from database.connection import engine,Base
from models.note_model import Note
from routes.note_routes import router

app=FastAPI(
    title="NOTES_API",
    description="CRUD+Database Connection+Dependency injection+Service layer",
    version="1.0.1"
)
app.include_router(router)
Base.metadata.create_all(bind=engine)

