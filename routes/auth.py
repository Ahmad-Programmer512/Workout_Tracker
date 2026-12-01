from fastapi import APIRouter, HTTPException, status, Depends, Cookie, Response
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from Database import schema, database, models
from sqlalchemy.orm import Session
from Token import oauth
from typing import Optional
from Token import hashing

router = APIRouter(tags=["Authorization"])

@router.post("/login")
def auth(user_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):

    user = db.query(models.User).filter(models.User.email == user_data.username).first()

    if user is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid email or password")

    if hashing.verify(user_data.password, user.password) is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid email or password")

    access_token = oauth.create_access_token(data={"user_id": user.id})

    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/Sign-Up")
def Sign_up(user: schema.User, db: Session = Depends(database.get_db)):
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    user.password = hashing.hash(user.password)
    
    new_user = models.User(**user.model_dump())
    
        
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {"message": "Sign up successful"}