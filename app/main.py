from fastapi import FastAPI

from app.database.connection import engine, Base
from app.models.user import User

Base.metadata.create_all(bind= engine)

app = FastAPI(title="SkillSwap API")

@app.get("/")
def home():
    return {
        "message": "Welcome to SkillSwap API"
    }