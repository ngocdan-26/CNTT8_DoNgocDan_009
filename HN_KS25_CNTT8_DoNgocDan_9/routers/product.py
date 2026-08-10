from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas.product import ProductCreate
from services.product_service import create_product
from services.product_service import get_all_products

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.get("")
def get_livestream(db: Session = Depends(get_db)):
    products = get_all_products(db)
    return {
        "statusCode": 200,
        "error": None,
        "message": "Lấy danh sách sản phẩm thành công",
        "data": products
    }


@router.post("")
def add_product(product: ProductCreate,db: Session = Depends(get_db)):
    new_ticket = create_product(product, db)

    return {
        "statusCode": 201,
        "error": None,
        "message": "Thêm sản phẩm thành công",
        "data": new_ticket
    }