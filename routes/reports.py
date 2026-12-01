from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Database import database, models

router = APIRouter(tags=["Reports"])

@router.get("/reports")
def workout_history(db: Session = Depends(database.get_db)):
    history = db.query(
        models.Workout.id,
        models.Workout.scheduled_at,
        models.Workout.name,
        models.WorkoutExercises.weight
    ).outerjoin(
        models.WorkoutExercises,
        models.Workout.id == models.WorkoutExercises.workout_id
    ).all()

    return [dict(row._mapping) for row in history]


@router.get("/reports_")
def workout_progress(db: Session = Depends(database.get_db)):
    workouts = db.query(models.Workout).all()
    exercises = db.query(models.WorkoutExercises).all()
    total_workouts = 0
    completed_workouts = 0
    pending_workouts = 0
    total_weight_lifted = 0


    for workout in workouts:
        total_workouts += 1

    for workout in workouts:
        if workout.status == "completed":
            completed_workouts += 1
    
    for workout in workouts:
        if workout.status == "pending":
            pending_workouts += 1

    for exercise in exercises:
        total_weight_lifted += exercise.weight

    progress = db.query(
        models.Workout.scheduled_at,
        models.Workout.name,
        models.WorkoutExercises.weight
    ).outerjoin(
        models.WorkoutExercises
    ).all()

    progress = [
        dict(row._mapping) for row in progress
    ]

    return {
        "total_workouts": total_workouts,
        "completed_workouts": completed_workouts,
        "pending_workouts": pending_workouts,
        "total_weight_lifted": total_weight_lifted,
        "progress": progress
    }