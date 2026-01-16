from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import get_db
from utils import get_current_customer

router = APIRouter(prefix="/bookings", tags=["Bookings"])

# Create a booking (Customer only)
@router.post("/", response_model=schemas.Booking)
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db), current_customer: models.Customer = Depends(get_current_customer)):
    # Check if tour exists and is approved
    tour = db.query(models.Tour).filter(models.Tour.id == booking.tour_id).first()
    if not tour:
        raise HTTPException(status_code=404, detail="Tour not found")
    
    if tour.status != "approved":
        raise HTTPException(status_code=400, detail="Tour is not available for booking")
    
    # Automatically set total_price from tour price
    new_booking = models.Booking(
        customer_id=current_customer.id,
        tour_id=booking.tour_id,
        total_price=tour.price
    )
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    
    return new_booking

# Get customer's own bookings
@router.get("/my-bookings", response_model=List[schemas.Booking])
def get_my_bookings(db: Session = Depends(get_db), current_customer: models.Customer = Depends(get_current_customer)):
    bookings = db.query(models.Booking).filter(models.Booking.customer_id == current_customer.id).all()
    return bookings

# Get booking by ID
@router.get("/{booking_id}", response_model=schemas.Booking)
def get_booking_by_id(booking_id: int, db: Session = Depends(get_db), current_customer: models.Customer = Depends(get_current_customer)):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    if booking.customer_id != current_customer.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this booking")
    
    return booking

# Cancel booking (Customer only - own bookings)
@router.delete("/{booking_id}")
def cancel_booking(booking_id: int, db: Session = Depends(get_db), current_customer: models.Customer = Depends(get_current_customer)):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    if booking.customer_id != current_customer.id:
        raise HTTPException(status_code=403, detail="Not authorized to cancel this booking")
    
    booking.status = "cancelled"
    db.commit()
    
    return {"detail": "Booking cancelled successfully"}
