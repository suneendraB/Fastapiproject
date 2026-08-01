from fastapi import FastAPI,APIRouter
from product import schemas,models
from sqlalchemy.orm import Session
from fastapi.params import Depends
from database import get_db
from typing import List
from fastapi.exceptions import HTTPException
from passlib.context import CryptContext




router = APIRouter(
    tags=['Sellers']
)

pwd_context = CryptContext(schemes=['bcrypt'],deprecated="auto")


# Route for sellers
@router.post('/sellers',response_model=schemas.DisplaySeller)
def create_seller(request:schemas.Sellers,db:Session=Depends(get_db)):
    hashedPassword = pwd_context.hash(request.password)
    new_seller = models.Seller(username=request.username,email=request.email,password=hashedPassword)
    db.add(new_seller)
    db.commit()
    db.refresh(new_seller)
    return new_seller



