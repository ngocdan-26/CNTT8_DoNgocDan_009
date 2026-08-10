from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base
class Categories(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100),nullable=False,unique=True)
    description = Column(String(255))
    tickets = relationship("Products",back_populates="categories")