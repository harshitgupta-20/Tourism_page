from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db

router = APIRouter(prefix="/customers", tags=["Customers"])

# Get all customers
@router.get("/", response_model=List[schemas.Customer])
def get_customers(db: Session = Depends(get_db)):
    customers = db.query(models.Customer).all()
    return customers
