from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models.destinations import Destination
from app.services.llm_service import generate_itinerary, generate_packing_list
router = APIRouter(prefix="/ai", tags=["AI"])
@router.post("/itinerary")
async def ai_itinerary(destination: str, num_days: int, preferences: str = "",session: Session = Depends(get_session)):
    dest = session.exec(select(Destination).where(Destination.name == destination)).first()
    if not dest:
        raise HTTPException(status_code=404, detail="Destination not found")
    try:
        itinerary = await generate_itinerary(dest.dict(), num_days, preferences)
        return {"itinerary": itinerary}
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"AI service failed: {e}")


@router.post("/packing-list")

async def ai_packing_list(destination: str, season: str, trip_type: str = "leisure",session: Session = Depends(get_session)):
    dest = session.exec(select(Destination).where(Destination.name == destination)).first()
    if not dest:
        raise HTTPException(status_code=404, detail="Destination not found")
    try:
        packing_list = await generate_packing_list(dest.dict(), season, trip_type)
        return {"packing_list": packing_list}
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"AI service failed: {e}")