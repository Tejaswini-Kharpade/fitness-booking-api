from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Booking, ClassSession, User
from auth import get_current_user
from schemas import BookingCreate
from datetime import datetime, timezone

router = APIRouter(prefix="/bookings", tags=["bookings"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", status_code=201)
def create_booking(
    booking_data: BookingCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if class exists
    class_session = db.query(ClassSession).filter(
        ClassSession.id == booking_data.class_id
    ).first()
    
    if not class_session:
        raise HTTPException(status_code=404, detail="Class not found")
    
    if class_session.availableSlots <= 0:
        raise HTTPException(status_code=400, detail="No available slots")
    
    # Create booking
    new_booking = Booking(
        user_id=current_user.id,
        class_id=booking_data.class_id,
        client_name=booking_data.client_name,
        client_email=booking_data.client_email
    )
    
    
    class_session.availableSlots -= 1
    
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    
    return {
        "message": "Booking successful",
        "booking_id": new_booking.id,
        "remaining_slots": class_session.availableSlots
    }

@router.get("/", response_model=list[dict])
def get_user_bookings(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id
    ).join(ClassSession).all()
    
    return [
        {
            "id": b.id,
            "class_id": b.class_id,
            "client_name": b.client_name,
            "client_email": b.client_email,
            "class_name": b.class_session.name
        }
        for b in bookings
    ]
