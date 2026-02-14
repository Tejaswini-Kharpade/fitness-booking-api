from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import and_
from datetime import datetime, timezone
from database import SessionLocal
from models import ClassSession, User
from auth import get_current_user
from schemas import ClassCreate, ClassResponse

router = APIRouter(prefix="/classes", tags=["classes"])

def get_db():  
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ClassResponse)
def create_class(
    class_data: ClassCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_class = ClassSession(**class_data.dict())
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    return new_class

@router.get("/", response_model=list[ClassResponse])
def get_classes(db: Session = Depends(get_db)):
    now = datetime.now(timezone.utc)
    upcoming = db.query(ClassSession).filter(
        ClassSession.dateTime > now
    ).all()
    return upcoming
