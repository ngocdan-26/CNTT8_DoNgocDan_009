from pydantic import BaseModel,Field

class ProductCreate(BaseModel):
    sku: str = Field(min_length=5,max_length=20)
    name: str = Field(min_length=2,max_length=200)
    price: float = Field(gt=0)
    stock_quantity: int = Field(gt=0)
    category_id: int
