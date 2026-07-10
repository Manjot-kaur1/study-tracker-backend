from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import User,Note
from Schemas.note import (NoteCreate,NoteUpdate,NoteResponse)
from database import get_db
from security import get_current_user

router = APIRouter()


@router.get("/notes", response_model=list[NoteResponse])
def get_all_notes(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    data = (
        db.query(Note)
        .filter(Note.user_id == current_user.user_id)
        .all()
    )
    return data


@router.get(
    "/notes/{note_id}",
    response_model=NoteResponse
)
def get_specific_note(
    note_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing_note = (db.query(Note).filter(Note.note_id == note_id).first())

    if existing_note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    if existing_note.user_id != current_user.user_id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )

    return existing_note

@router.post("/notes",
response_model=NoteResponse,
status_code=status.HTTP_201_CREATED)

def create_notes(
    note:NoteCreate,
    current_user: User = Depends(get_current_user),
    db:Session=Depends(get_db)
    ):

    new_note = Note(
        user_id=current_user.user_id,
        title=note.title,
        content=note.content,
        category=note.category,
        status=note.status,
        tags=note.tags
    )
    try:
        db.add(new_note)
        db.commit()
        db.refresh(new_note)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="not able to creat note"
        )
    return new_note

@router.put(
    "/notes/{note_id}",
    response_model=NoteResponse,
    status_code=status.HTTP_200_OK
)
def update_note(
    note_id: int,
    note: NoteUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing_note = (db.query(Note).filter(Note.note_id == note_id).first())

    if existing_note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    if existing_note.user_id != current_user.user_id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )

    existing_note.title = note.title
    existing_note.content = note.content
    existing_note.category = note.category
    existing_note.status = note.status
    existing_note.tags = note.tags

    try:
        db.commit()
        db.refresh(existing_note)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not update note"
        )

    return existing_note
    
@router.delete("/notes/{note_id}")
def delete_notes(
    note_id:int,
    current_user: User = Depends(get_current_user),
    db:Session=Depends(get_db)
    ):
    existing_note = db.query(Note).filter(Note.note_id==note_id).first()
    if not existing_note:
        raise HTTPException(
            status_code=404,
            detail="No notes with that id"
        )
    if existing_note.user_id != current_user.user_id:
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )

    try:
        db.delete(existing_note)
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Delete failed"
        )
    return {
        "message":
        "notes deleted"
    }
