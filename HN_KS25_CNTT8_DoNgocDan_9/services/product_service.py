from fastapi import HTTPException

from models.categorie import Categories
from models.product import Products


def get_all_products(db):
    return db.query(Products).all()

def create_product(product, db):
    categorie = db.query(Categories).filter(Categories.id == product.category_id).first()
    if categorie is None:
        raise HTTPException(
            status_code=404,
            detail="Phim không tồn tại"
        )

    existed_product = db.query(Products).filter(Products.sku == product.sku).first()
    
    if existed_product:
        raise HTTPException(
            status_code=400,
            detail="Mã sản phẩm đã tồn tại"
        )

    new_product = Products(
        sku=product.sku,
        name=product.name,
        price=product.price,
        stock_quantity = product.stock_quantity,
        category_id=product.category_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product