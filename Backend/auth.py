from fastapi import APIRouter, HTTPException, Depends, Form
from sqlalchemy.orm import Session
import models, schemas
from database import get_db
from passlib.context import CryptContext
from utils import create_token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(tags=["Authentication"])

# Unified Signup
@router.post("/signup", response_model=schemas.UserOut)
def signup(user: schemas.UserSignup, db: Session = Depends(get_db)):
    # Validate role
    if user.role not in ["customer", "admin", "provider"]:
        raise HTTPException(status_code=400, detail="Role must be 'customer', 'admin', or 'provider'")
    
    hashed_password = pwd_context.hash(user.password)
    
    # Create user based on role
    if user.role == "customer":
        # Check existing customer
        existing = db.query(models.Customer).filter(models.Customer.email == user.email).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        new_user = models.Customer(
            username=user.username,
            email=user.email,
            password=hashed_password
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        return schemas.UserOut(
            id=new_user.id,
            username=new_user.username,
            email=new_user.email,
            role="customer"
        )
    
    elif user.role == "admin":
        # Check existing admin
        existing = db.query(models.Admin).filter(models.Admin.email == user.email).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        new_user = models.Admin(
            username=user.username,
            email=user.email,
            password=hashed_password
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        return schemas.UserOut(
            id=new_user.id,
            username=new_user.username,
            email=new_user.email,
            role="admin"
        )
    
    else:  # provider
        # Check existing provider
        existing = db.query(models.Provider).filter(models.Provider.email == user.email).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        new_user = models.Provider(
            company_name=user.username,
            email=user.email,
            password=hashed_password
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        return schemas.UserOut(
            id=new_user.id,
            username=new_user.company_name,
            email=new_user.email,
            role="provider"
        )

# Unified login endpoint for Swagger UI OAuth2
@router.post("/login", response_model=schemas.Token)
def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    # Try Customer
    db_customer = db.query(models.Customer).filter(models.Customer.username == username).first()
    if db_customer and pwd_context.verify(password, db_customer.password):
        token = create_token(db_customer.id, "customer")
        return {"access_token": token, "token_type": "bearer"}
    
    # Try Admin
    db_admin = db.query(models.Admin).filter(models.Admin.username == username).first()
    if db_admin and pwd_context.verify(password, db_admin.password):
        token = create_token(db_admin.id, "admin")
        return {"access_token": token, "token_type": "bearer"}
    
    # Try Provider
    db_provider = db.query(models.Provider).filter(models.Provider.company_name == username).first()
    if db_provider and pwd_context.verify(password, db_provider.password):
        token = create_token(db_provider.id, "provider")
        return {"access_token": token, "token_type": "bearer"}
    
    raise HTTPException(status_code=401, detail="Invalid username or password")
