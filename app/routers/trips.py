from fastapi import APIRouter
router = APIRouter(prefix="/trips", tags=["Saved Trips"])

@router.post("/")
def save_trip():
    return {"message": "save trip - TODO"}

@router.get("/mine")
def my_trips():
    return {"message": "my saved trips - TODO"}