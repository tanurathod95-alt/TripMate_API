from fastapi import FastAPI
from sqlmodel import SQLModel
from sqlalchemy.exc import OperationalError
from app.database import engine
from app.routers import destinations,auth,trending,ai,trips
from app.middlewares.logging_middleware import log_requests
from app.routers import destinations,auth,trending,ai,trips
app=FastAPI()

@app.on_event("startup")
def on_startup():
    try:
        SQLModel.metadata.create_all(engine)
        print("database connected succssfully")
    except OperationalError as e:
        print("database connection failed",e)

@app.get("/")
def home():
    return{
        "message":"WELCOME TO TRAVELLERPLANNER API 1.0!"
    }

app.include_router(destinations.router)
app.include_router(auth.router)
app.include_router(trending.router)
app.include_router(ai.router)
app.include_router(trips.router)

app.middleware("http")(log_requests)