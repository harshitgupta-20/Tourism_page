from sqlalchemy import Column, Integer, String, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from database import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    bookings = relationship("Booking", back_populates="customer")

class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    approved_tours = relationship("Tour", back_populates="approved_by_admin")

class Provider(Base):
    __tablename__ = "providers"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    tours = relationship("Tour", back_populates="provider")

class Tour(Base):
    __tablename__ = "tours"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    price = Column(Float)
    provider_id = Column(Integer, ForeignKey("providers.id"))
    admin_id = Column(Integer, ForeignKey("admins.id"), nullable=True)
    status = Column(String, default="pending")  # pending, approved, rejected

    provider = relationship("Provider", back_populates="tours")
    approved_by_admin = relationship("Admin", back_populates="approved_tours")
    bookings = relationship("Booking", back_populates="tour")

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    tour_id = Column(Integer, ForeignKey("tours.id"))
    total_price = Column(Float)
    status = Column(String, default="pending")  # pending, confirmed, cancelled

    customer = relationship("Customer", back_populates="bookings")
    tour = relationship("Tour", back_populates="bookings")