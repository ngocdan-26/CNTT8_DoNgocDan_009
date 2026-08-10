
from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db
from services.categorie_service import delete_categorie

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

@router.delete("/{cat_id}")
def remove_movie(cat_id: int,db: Session = Depends(get_db)):
    delete_categorie(cat_id, db)
    return {
        "statusCode": 200,
        "error": None,
        "message": "Xóa phim thành công",
        "data": None
    }