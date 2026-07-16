from fastapi import APIRouter
router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login")
def login():
    return{
        "message":f"the login successuflly"
    }

@router.post("/signin")
def sigin():
    return{
        "message":f"the sigin successuflly"
    }

@router.get("/profile")
def profile():
    return{
        "message":f"profile protected"
    }
