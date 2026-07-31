from fastapi import FastAPI,HTTPException
from product import schemas
from database import engine,SessionLocal
from product import models
from fastapi.params import Depends
from sqlalchemy.orm import Session
from typing import List

app = FastAPI()

models.Base.metadata.create_all(engine)

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()




@app.post('/product')
def add(request:schemas.Product,db:Session=Depends(get_db)):
    new_product = models.Product(name=request.name, description=request.description,price=request.price)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)


    return new_product


@app.get('/products',response_model=List[schemas.ShowProduct])
def all_products(db:Session=Depends(get_db)):
    products=db.query(models.Product).all()
    return products

@app.get('/product/{id}',response_model=schemas.ShowProduct)
def product(id,db:Session=Depends(get_db)):
    product= db.query(models.Product).filter(models.Product.id==id).first()
    return product

@app.delete('/product/{id}')
def product(id,db:Session=Depends(get_db)):
    db.query(models.Product).filter(models.Product.id==id).delete(synchronize_session=False)
    db.commit()
    return {"message":"Item got deleted"}


@app.put('/product/{id}',response_model=schemas.ShowProduct)
def product(id,request:schemas.Product,db:Session=Depends(get_db)):
    product_query = db.query(models.Product).filter(models.Product.id==id)
    if not product_query.first():
        raise HTTPException(status_code=404,detail="Product not found")

    product_query.update(request.model_dump())
    db.commit()
    return {'message':'Product updated'}
