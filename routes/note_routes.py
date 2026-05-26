from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from dependencies.database import get_db
from services.note_service import create_note_service,get_all_notes_service
from schemas.note_schema import NoteCreate, NoteResponse

router=APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

@router.post("/",response_model=NoteResponse,status_code=status.HTTP_201_CREATED)
def create_note(note:NoteCreate,db:Session=Depends(get_db)):
    return create_note_service(note,db)

@router.get("/",response_model=list[NoteResponse])
def get_all_notes(db:Session=Depends(get_db)):
    return get_all_notes_service(db)