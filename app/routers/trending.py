from fastapi import APIRouter
router = APIRouter(prefix="/trending", tags=["Trending"])

@router.get("/")
def overall_trending():
    return {"message": "overall trending destinations - TODO"}

@router.get("/region/{region}")
def region_trending(region: str):
    return {"message": f"trending in {region} - TODO"}

@router.get("/compare")
def compare_destinations(dest1: str, dest2: str):
    return {"message": f"compare {dest1} vs {dest2} - TODO"}