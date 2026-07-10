from pydantic import BaseModel
from datetime import datetime



class NoteCreate(BaseModel):

    title: str

    content: str

    category: str

    status: str

    tags: list[str]


class NoteResponse(BaseModel):

    note_id: int

    user_id: int

    title: str

    content: str

    category: str

    status: str

    tags: list[str]

    created_at: datetime

    class Config:
        from_attributes = True

class NoteUpdate(BaseModel):
    title: str
    content: str
    category: str
    status: str
    tags: list[str]