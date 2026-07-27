from fastapi import APIRouter,Depends,HTTPException
from sqlmodel import Session,select
from app.database import get_session
from app.models.destinations import Destination,DestinationMetric
from app.models.user import User
from app.seed.seed_runner import run_seed
from app.services.dependencies import get_current_user,require_admin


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




@router.post("/",status_code=201)
def add_destination(destination:Destination,session:Session=Depends(get_session),admin:User=Depends(require_admin)):
    existing=session.exec(select(Destination).where(Destination.name==destination.name)).first()
    if existing:
        raise HTTPException(status_code=400,detail="Destination already exist")
    destination.id=None
    session.add(destination)
    session.commit()
    session.refresh(destination)
    return destination

@router.put("/{destination_id}")
def update_destination(destination_id: int,updated:Destination,session:Session=Depends(get_session),admin:User=Depends(require_admin)):
    destination=session.get(Destination,destination_id)
    
    if not destination:
        raise HTTPException(status_code=404,detail="Destination not found")
    destination.name=updated.name
    destination.country=updated.name
    destination.region=updated.region
    destination.best_season=updated.best_season

    session.add(destination)
    session.commit()
    session.refresh(destination)
    return destination
    

@router.get("/{destination_id}/seasons")
def destination_seasons(destination_id: int,session:Session=Depends(get_session)):
    statement=select(Destination).where(Destination.id==destination_id)
    destination=session.get(Destination,destination_id)
    if not destination:
        raise HTTPException(status_code=404,detail="Destination not found")
    return {"Best_season":destination.best_season}