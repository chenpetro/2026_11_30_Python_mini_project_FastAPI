from fastapi import APIRouter

router = APIRouter(prefix="/loot", tags=["loot"])

@router.get("/")
def loot_check():
    return {"message": "'/loot' works!"}