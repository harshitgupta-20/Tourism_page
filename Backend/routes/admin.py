from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db
from utils import get_current_admin

router = APIRouter(prefix="/admin", tags=["Admin"])

# Get all pending tours
@router.get("/tours/pending", response_model=List[schemas.Tour])
def get_pending_tours(db: Session = Depends(get_db), admin: models.Admin = Depends(get_current_admin)):
    tours = db.query(models.Tour).filter(models.Tour.status == "pending").all()
    return tours

# Approve a tour
@router.post("/tours/{tour_id}/approve")
def approve_tour(tour_id: int, db: Session = Depends(get_db), admin: models.Admin = Depends(get_current_admin)):
    tour = db.query(models.Tour).filter(models.Tour.id == tour_id).first()
    if not tour:
        raise HTTPException(status_code=404, detail="Tour not found")
    
    tour.status = "approved"
    tour.admin_id = admin.id
    db.commit()
    db.refresh(tour)
    
    return {"detail": "Tour approved successfully", "tour_id": tour.id, "status": tour.status}

# Reject a tour
@router.post("/tours/{tour_id}/reject")
def reject_tour(tour_id: int, db: Session = Depends(get_db), admin: models.Admin = Depends(get_current_admin)):
    tour = db.query(models.Tour).filter(models.Tour.id == tour_id).first()
    if not tour:
        raise HTTPException(status_code=404, detail="Tour not found")
    
    tour.status = "rejected"
    tour.admin_id = admin.id
    db.commit()
    db.refresh(tour)
    
    return {"detail": "Tour rejected successfully", "tour_id": tour.id, "status": tour.status}

# Get all approved tours
@router.get("/tours/approved", response_model=List[schemas.Tour])
def get_approved_tours(db: Session = Depends(get_db), admin: models.Admin = Depends(get_current_admin)):
    tours = db.query(models.Tour).filter(models.Tour.status == "approved").all()
    return tours

# Get all rejected tours
@router.get("/tours/rejected", response_model=List[schemas.Tour])
def get_rejected_tours(db: Session = Depends(get_db), admin: models.Admin = Depends(get_current_admin)):
    tours = db.query(models.Tour).filter(models.Tour.status == "rejected").all()
    return tours

# Get all bookings
@router.get("/bookings", response_model=List[schemas.Booking])
def get_all_bookings(db: Session = Depends(get_db), admin: models.Admin = Depends(get_current_admin)):
    bookings = db.query(models.Booking).all()
    return bookings
