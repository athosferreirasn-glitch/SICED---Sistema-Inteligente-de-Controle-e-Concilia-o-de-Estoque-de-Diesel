from fastapi import APIRouter

router = APIRouter(prefix="/api")

@router.get("/")
def return_informations():
    return {
        "name": "SICED",
        "versão": "1.0.0",
        "status": "online"
    }