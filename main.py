from fastapi import FastAPI
from routes import auth, crud_workout, exercises, reports
from Database.database import Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(crud_workout.router)
app.include_router(exercises.router)
app.include_router(reports.router)