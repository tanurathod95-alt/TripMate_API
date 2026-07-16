from fastapi import APIRouter
router = APIRouter(prefix="/ai", tags=["AI"])

@router.post("/itinerary")
def ai_itinerary():
    return {"message": "AI day-wise itinerary - TODO"}

@router.post("/packing-list")
def ai_packing_list():
    return {"message": "AI packing list suggestion - TODO"}