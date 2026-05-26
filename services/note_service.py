from sqlalchemy.orm import Session
from models.note_model import Note
from schemas.note_schema import NoteCreate

def create_note_service(note:NoteCreate,db:Session):
    new_note=Note(
        title=note.title,
        content=note.content
    )
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

def get_all_notes_service(db:Session):
    return db.query(Note).all()


