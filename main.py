from fastapi import FastAPI
from Routers.user import router as user_router
from Routers.note import router as note_router
from Routers.auth import router as auth_router

app = FastAPI()

app.include_router(user_router)
app.include_router(note_router)
app.include_router(auth_router)