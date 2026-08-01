from fastapi import APIRouter,status
from product import schemas,models
from sqlalchemy.orm import Session
from fastapi.params import Depends
from database import get_db
from typing import List
from fastapi.exceptions import HTTPException
from routers.login import get_current_user


router = APIRouter(
    prefix='/product',
    tags=['Products']
)


@router.post('/',status_code=status.HTTP_201_CREATED)
def add(request:schemas.Product,db:Session=Depends(get_db)):
    new_product = models.Product(name=request.name, description=request.description,price=request.price,seller_id=1)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.get('/',response_model=List[schemas.ShowProduct],status_code=status.HTTP_202_ACCEPTED)
def all_products(db:Session=Depends(get_db),current_user:schemas.Sellers=Depends(get_current_user)):
    products=db.query(models.Product).all()
    return products

@router.get('/{id}',response_model=schemas.ShowProduct)
def product(id,db:Session=Depends(get_db)):
    product= db.query(models.Product).filter(models.Product.id==id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,deatil="Product not found")
    return product

@router.delete('/{id}')
def product(id,db:Session=Depends(get_db)):
    db.query(models.Product).filter(models.Product.id==id).delete(synchronize_session=False)
    db.commit()
    return {"message":"Item got deleted"}


@router.put('/{id}',response_model=schemas.ShowProduct)
def product(id,request:schemas.Product,db:Session=Depends(get_db)):
    product_query = db.query(models.Product).filter(models.Product.id==id)
    if not product_query.first():
        raise HTTPException(status_code=404,detail="Product not found")

    product_query.update(request.model_dump())
    db.commit()
    return {'message':'Product updated'}
