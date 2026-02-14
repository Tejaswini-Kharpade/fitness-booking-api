from fastapi import FastAPI
from database import engine, Base
from routes.users import router as users_router
from routes.classes import router as classes_router  
from routes.bookings import router as bookings_router

Base.metadata.create_all(bind=engine)

app = FastAPI()


app.include_router(users_router, tags=["users"])  
app.include_router(classes_router, tags=["classes"])
app.include_router(bookings_router, tags=["bookings"])
