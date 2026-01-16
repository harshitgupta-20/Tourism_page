from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db

router = APIRouter(prefix="/tours", tags=["Tours"])

# Get all tours (Public)
@router.get("/", response_model=List[schemas.Tour])
def get_all_tours(db: Session = Depends(get_db)):
    tours = db.query(models.Tour).all()
    return tours

# Get approved tours only (Public - for customers to browse)
@router.get("/approved", response_model=List[schemas.Tour])
def get_approved_tours(db: Session = Depends(get_db)):
    tours = db.query(models.Tour).filter(models.Tour.status == "approved").all()
    return tours

# Get tour by ID (Public)
@router.get("/{tour_id}", response_model=schemas.Tour)
def get_tour_by_id(tour_id: int, db: Session = Depends(get_db)):
    tour = db.query(models.Tour).filter(models.Tour.id == tour_id).first()
    if not tour:
        raise HTTPException(status_code=404, detail="Tour not found")
    return tour
