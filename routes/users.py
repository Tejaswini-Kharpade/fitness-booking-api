from fastapi import APIRouter, Depends, HTTPException, status  
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm  
from database import SessionLocal
from models import User
from auth import verify_password, create_access_token, hash_password, get_current_user
from schemas import UserCreate, Token  
from fastapi.security import OAuth2PasswordRequestForm



router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created successfully"}



@router.post("/login")  
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}



@router.get("/me")
def test_protected(current_user: User = Depends(get_current_user)):
    return {"message": f"Hello {current_user.email}, this is protected!"}
