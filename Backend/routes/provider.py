from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db
from utils import get_current_provider

router = APIRouter(prefix="/providers", tags=["Providers"])

# Get all providers
@router.get("/", response_model=List[schemas.Provider])
def get_providers(db: Session = Depends(get_db)):
    providers = db.query(models.Provider).all()
    return providers

# Create a tour (Provider only)
@router.post("/tours", response_model=schemas.Tour)
def create_tour(tour: schemas.TourCreate, db: Session = Depends(get_db), current_provider: models.Provider = Depends(get_current_provider)):
    new_tour = models.Tour(
        title=tour.title,
        description=tour.description,
        price=tour.price,
        provider_id=current_provider.id,
        status="pending"  # Tours are pending until admin approves
    )
    db.add(new_tour)
    db.commit()
    db.refresh(new_tour)
    
    return new_tour

# Get provider's own tours
@router.get("/my-tours", response_model=List[schemas.Tour])
def get_my_tours(db: Session = Depends(get_db), current_provider: models.Provider = Depends(get_current_provider)):
    tours = db.query(models.Tour).filter(models.Tour.provider_id == current_provider.id).all()
    return tours

# Update own tour (Provider only)
@router.put("/tours/{tour_id}", response_model=schemas.Tour)
def update_tour(tour_id: int, updated_tour: schemas.TourCreate, db: Session = Depends(get_db), current_provider: models.Provider = Depends(get_current_provider)):
    tour = db.query(models.Tour).filter(models.Tour.id == tour_id).first()
    if not tour:
        raise HTTPException(status_code=404, detail="Tour not found")
    
    if tour.provider_id != current_provider.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this tour")
    
    tour.title = updated_tour.title
    tour.description = updated_tour.description
    tour.price = updated_tour.price
    tour.status = "pending"  # Reset to pending after update for admin review
    tour.admin_id = None
    db.commit()
    db.refresh(tour)
    
    return tour

# Delete own tour (Provider only)
@router.delete("/tours/{tour_id}")
def delete_tour(tour_id: int, db: Session = Depends(get_db), current_provider: models.Provider = Depends(get_current_provider)):
    tour = db.query(models.Tour).filter(models.Tour.id == tour_id).first()
    if not tour:
        raise HTTPException(status_code=404, detail="Tour not found")
    
    if tour.provider_id != current_provider.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this tour")
    
    db.delete(tour)
    db.commit()
    
    return {"detail": "Tour deleted successfully"}

# Get bookings for provider's tours
@router.get("/my-bookings", response_model=List[schemas.Booking])
def get_my_tour_bookings(db: Session = Depends(get_db), current_provider: models.Provider = Depends(get_current_provider)):
    bookings = db.query(models.Booking).join(models.Tour).filter(models.Tour.provider_id == current_provider.id).all()
    return bookings
