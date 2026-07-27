from fastapi import APIRouter,Depends,HTTPException
from sqlmodel import Session,select
from  datetime import date
from app.database import get_session
from app.models.trip import Trip
from app.models.destinations import Destination
from app.models.user import User
from app.services.dependencies import get_current_user
router = APIRouter(prefix="/trips", tags=["Saved Trips"])

@router.post("/",status_code=201)
def save_trip(destination_id:int,start_date:date,end_date:date,budget:float,ai_itineray:str=None,session:Session=Depends(get_session),current_user:User=Depends(get_current_user)):
    destination=session.get(Destination,destination_id)
    if not destination:
        raise HTTPException(status_code=400,detail="Destination not found")
    if end_date <start_date:
        raise HTTPException(status_code=400,detail="end_date cannotbe earlier than the start_date ")
    
    trip=Trip(
        user_id=current_user.id,
        destination_id=destination_id,
        start_date=end_date,
        end_date=end_date,
        budget=budget,
        ai_itinerary=ai_itineray,
    )
    session.add(trip)
    session.commit()
    session.refresh(trip)
    return trip

    

@router.get("/mine")
def my_trips(session:Session=Depends(get_session),current_user:User=Depends(get_current_user)):
    statement=select(Trip).where(Trip.user_id==current_user.id)
    return session.exec(statement).all()