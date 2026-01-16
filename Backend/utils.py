from jose import JWTError, jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from database import get_db

SECRET_KEY = "QkEfytH_Oxxz0wZFuaIZfVMvw6Gn_eMCuv2sikqo3Jl7tpC1ciml_fhRTYSSDe56jb8"
ALGORITHM = "HS256"

# Single OAuth2 scheme for Swagger UI compatibility
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

def create_token(user_id: int, role: str):
    return jwt.encode({"user_id": user_id, "role": role}, SECRET_KEY, algorithm=ALGORITHM)

def get_current_customer(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("user_id")
        role: str = payload.get("role")
        
        if user_id is None or role != "customer":
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        
        from models import Customer
        customer = db.query(Customer).filter(Customer.id == user_id).first()
        if customer is None:
            raise HTTPException(status_code=404, detail="Customer not found")
        
        return customer
    
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

def get_current_admin(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("user_id")
        role: str = payload.get("role")
        
        if user_id is None or role != "admin":
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        
        from models import Admin
        admin = db.query(Admin).filter(Admin.id == user_id).first()
        if admin is None:
            raise HTTPException(status_code=404, detail="Admin not found")
        
        return admin
    
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

def get_current_provider(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("user_id")
        role: str = payload.get("role")
        
        if user_id is None or role != "provider":
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        
        from models import Provider
        provider = db.query(Provider).filter(Provider.id == user_id).first()
        if provider is None:
            raise HTTPException(status_code=404, detail="Provider not found")
        
        return provider
    
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
