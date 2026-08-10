from fastapi import FastAPI

from database import Base
from database import engine

from routers.product import router as product_router
from routers.categorie import router as categorie_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(product_router)
app.include_router(categorie_router)