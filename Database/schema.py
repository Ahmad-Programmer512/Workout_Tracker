from pydantic import BaseModel
from datetime import datetime
from typing import List

class User(BaseModel):
    email: str
    username: str
    password: str

class WorkoutExercise(BaseModel):
    exercise_id: int
    sets: int
    reps: int
    weight: float


class Workout(BaseModel):
    name: str
    description: str
    status: str
    scheduled_at: datetime
    exercises: List[WorkoutExercise]

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: int | None = None