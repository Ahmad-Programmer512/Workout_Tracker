from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Database import database, models

router = APIRouter(tags=["View_Exercises"], prefix="/exercises")

@router.get("")
def view_exercises(db: Session = Depends(database.get_db)):
    exercises = db.query(models.Exercises).all()

    return {"data": exercises}