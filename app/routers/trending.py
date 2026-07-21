from fastapi import APIRouter,Depends
from sqlmodel import Session
from app.database import get_session
from app.services.trending_service import get_overall_trending
router = APIRouter(prefix="/trending", tags=["Trending"])

@router.get("/")
def overall_trending(session:Session=Depends(get_session)):
    return get_overall_trending(session)

@router.get("/region/{region}")
def region_trending(region: str):
    return {"message": f"trending in {region} - TODO"}

@router.get("/compare")
def compare_destinations(dest1: str, dest2: str):
    return {"message": f"compare {dest1} vs {dest2} - TODO"}