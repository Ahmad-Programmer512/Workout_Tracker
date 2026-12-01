from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from Database import database, models, schema
from Token import oauth


router = APIRouter(prefix="/workout", tags=["CRUD Workout"])

@router.get("")
def view_workout(db: Session = Depends(database.get_db), current_user=Depends(oauth.get_current_user)):
    workouts = db.query(models.Workout).filter(
        models.Workout.user_id == current_user.id
    ).all()

    return {"data": workouts}

@router.post("/workouts", status_code=status.HTTP_201_CREATED)
def add_workout(
    workout: schema.Workout,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(oauth.get_current_user)
):

    try:
        new_workout = models.Workout(
            user_id=current_user.id,
            name=workout.name,
            description=workout.description,
            status=workout.status,
            scheduled_at=workout.scheduled_at
        )

        db.add(new_workout)
        db.flush()

        for exercise in workout.exercises:

            existing_exercise = db.query(models.Exercises).filter(models.Exercises.id == exercise.exercise_id).first()

            if existing_exercise is None:
                raise HTTPException(404, f"Exercise ID {exercise.exercise_id} not found")

            new_exercise = models.WorkoutExercises(
                workout_id=new_workout.id,
                exercise_id=exercise.exercise_id,
                sets=exercise.sets,
                reps=exercise.reps,
                weight=exercise.weight
            )

            db.add(new_exercise)

        db.commit()
        db.refresh(new_workout)

        return {
            "message": "Workout created successfully",
            "workout_id": new_workout.id
        }

    except Exception:
        db.rollback()
        raise

@router.put("")
def update_workout(workout_id: int, workout: schema.Workout, db: Session = Depends(database.get_db)):
    db_workout = db.query(models.Workout).filter(models.Workout.id == workout_id).first()

    if db_workout is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout not found",
        )

    db_workout.name = workout.name
    db_workout.description = workout.description
    db_workout.scheduled_at = workout.scheduled_at
    db_workout.status = workout.status

    db.query(models.WorkoutExercises).filter(models.WorkoutExercises.workout_id == db_workout.id).delete()

    for item in workout.exercises:
        new_exercise = models.WorkoutExercises(
            workout_id=db_workout.id,
            exercise_id=item.exercise_id,
            sets=item.sets,
            reps=item.reps,
            weight=item.weight,
        )
        db.add(new_exercise)

    db.commit()
    db.refresh(db_workout)

    return {"message": "Updated successfully 🙂"}


@router.delete("")
def delete_workout(workout_id: int, db: Session = Depends(database.get_db)):
    db_workout = db.query(models.Workout).filter(models.Workout.id == workout_id).first()

    if db_workout is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Workout not found")

    db.delete(db_workout)
    db.commit()

    return {"message": "Deleted successfully 🙂"}