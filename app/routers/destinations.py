from fastapi import APIRouter
router = APIRouter(prefix="/destinations", tags=["Destinations"])

@router.get("/")
def list_destinations():
    return {"message": "list all destinations - TODO"}

@router.get("/{destination_id}")
def get_destination(destination_id: int):
    return {"message": f"get destination {destination_id} - TODO"}

@router.post("/")
def add_destination():
    return {"message": "add destination - TODO (admin only)"}

@router.put("/{destination_id}")
def update_destination(destination_id: int):
    return {"message": f"update destination {destination_id} - TODO"}

@router.get("/{destination_id}/seasons")
def destination_seasons(destination_id: int):
    return {"message": f"season-wise metrics for destination {destination_id}"}