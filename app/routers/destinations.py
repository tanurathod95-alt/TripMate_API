from fastapi import APIRouter,Depends,HTTPException
from sqlmodel import Session,select
from app.database import get_session
from app.models.destinations import Destination,DestinationMetric
from app.seed.seed_runner import run_seed

router = APIRouter(prefix="/destinations", tags=["Destinations"])

@router.get("/")
def list_destinations(session:Session=Depends(get_session)):
    destination= session.exec(select(Destination)).all()

    if len(destination)==0:
        run_seed()
        destination= session.exec(select(Destination)).all()
    return destination


@router.get("/{destination_id}")
def get_destination(destination_id: int,session:Session=Depends(get_session)):
    destination=session.get(Destination,destination_id)
    if not destination:
        raise HTTPException(status_code=404,detail="not found")
        return destination




@router.post("/")
def add_destination():
    return {"message": "add destination - TODO (admin only)"}

@router.put("/{destination_id}")
def update_destination(destination_id: int):
    return {"message": f"update destination {destination_id} - TODO"}

@router.get("/{destination_id}/seasons")
def destination_seasons(destination_id: int,session:Session=Depends(get_session)):
    statement=select(DestinationMetric).where(DestinationMetric.destination_id==destination_id)
    return session.exec(statement).all()