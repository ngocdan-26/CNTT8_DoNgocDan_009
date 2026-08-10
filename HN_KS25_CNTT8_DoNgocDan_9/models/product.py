from sqlalchemy import Column,Integer,String,Float,ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Products(Base):
    __tablename__ = "products"

    id = Column(Integer,primary_key=True,index=True)
    sku = Column(String(20),nullable=False,unique=True)
    name = Column(String(200),nullable=False)
    price = Column(Float,nullable=False)
    stock_quantity = Column(Integer)
    category_id = Column(Integer,ForeignKey("categories.id"),nullable=False)
    movie = relationship("Categories",back_populates="products")