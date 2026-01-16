from pydantic import BaseModel, EmailStr
from typing import Optional

# Unified User Schemas
class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str  # "customer", "admin", "provider"

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    role: str

    class Config:
        from_attributes = True

# Customer Schemas
class CustomerBase(BaseModel):
    username: str
    email: EmailStr

class CustomerCreate(CustomerBase):
    password: str

class Customer(CustomerBase):
    id: int

    class Config:
        from_attributes = True

# Admin Schemas
class AdminBase(BaseModel):
    username: str
    email: EmailStr

class AdminCreate(AdminBase):
    password: str

class Admin(AdminBase):
    id: int

    class Config:
        from_attributes = True

# Provider Schemas
class ProviderBase(BaseModel):
    company_name: str
    email: EmailStr

class ProviderCreate(ProviderBase):
    password: str

class Provider(ProviderBase):
    id: int

    class Config:
        from_attributes = True

# Tour Schemas
class TourBase(BaseModel):
    title: str
    description: str
    price: float

class TourCreate(TourBase):
    pass

class Tour(TourBase):
    id: int
    provider_id: int
    admin_id: Optional[int] = None
    status: str

    class Config:
        from_attributes = True

# Booking Schemas
class BookingBase(BaseModel):
    tour_id: int

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: int
    customer_id: int
    status: str

    class Config:
        from_attributes = True

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
