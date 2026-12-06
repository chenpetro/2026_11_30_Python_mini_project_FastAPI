from fastapi import APIRouter

router = APIRouter(prefix="/exchange", tags=["exchange"])

@router.get("/")
def exchange_check():
    return {"message": "'/exchange' works!"}