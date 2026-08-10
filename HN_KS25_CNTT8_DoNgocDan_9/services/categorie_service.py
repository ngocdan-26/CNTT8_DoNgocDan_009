from fastapi import HTTPException

from models.categorie import Categories


def delete_categorie(cat_id, db):

    categorie = db.query(Categories).filter(Categories.id == cat_id).first()

    if categorie is None:
        raise HTTPException(
            status_code=404,
            detail="Danh mục không tồn tại"
        )

    if len(categorie.tickets) > 0:
        raise HTTPException(
            status_code=400,
            detail="Không thể xóa danh mục vì đang có sản phẩm thuộc danh mục này"
        )

    db.delete(categorie)
    db.commit()

    return {
        "message": "Xóa danh mục thành công"
    }