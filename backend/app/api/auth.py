from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.services.email_service import send_password_reset_email
from pydantic import BaseModel, EmailStr
from datetime import datetime, timedelta
import random
import jwt
import os
import bcrypt

router = APIRouter()

# Password hashing using bcrypt directly
def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))

# JWT Setup
SECRET_KEY = os.getenv("JWT_SECRET", "super-secret-local-key-12345")
ALGORITHM = "HS256"

from fastapi.security import OAuth2PasswordBearer
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

# Pydantic Schemas
class UserSignup(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ForgotPasswordReq(BaseModel):
    email: EmailStr

class ResetPasswordReq(BaseModel):
    email: EmailStr
    reset_token: str
    new_password: str

class ChangePasswordReq(BaseModel):
    current_password: str
    new_password: str

def create_access_token(data: dict, expires_delta: timedelta = timedelta(hours=24)):
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

@router.post("/signup")
def signup(user_data: UserSignup, db: Session = Depends(get_db)):
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered.")
    
    # Create new user
    hashed_password = hash_password(user_data.password)
    db_user = User(email=user_data.email, password_hash=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Auto-login after signup
    token = create_access_token({"sub": db_user.email})
    return {"message": "Signup successful", "token": token, "email": db_user.email}

@router.post("/login")
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email).first()
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    
    token = create_access_token({"sub": user.email})
    return {"message": "Login successful", "token": token, "email": user.email}

@router.post("/forgot-password")
def forgot_password(req: ForgotPasswordReq, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()
    if not user:
        # We generally don't want to expose if an email exists, but for demo purposes:
        raise HTTPException(status_code=404, detail="Email not found.")
    
    # Generate 6-digit code
    code = f"{random.randint(100000, 999999)}"
    user.reset_token = code
    user.reset_token_expiration = datetime.utcnow() + timedelta(minutes=15)
    db.commit()
    
    # Send Email
    try:
        send_password_reset_email(user.email, code)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to send email. Please try again later.")
        
    return {"message": "Password reset code sent."}

@router.post("/reset-password")
def reset_password(req: ResetPasswordReq, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Email not found.")
    
    if user.reset_token != req.reset_token:
        raise HTTPException(status_code=400, detail="Invalid recovery code.")
        
    if user.reset_token_expiration and datetime.utcnow() > user.reset_token_expiration:
        raise HTTPException(status_code=400, detail="Recovery code has expired.")
        
    # Reset password
    user.password_hash = hash_password(req.new_password)
    user.reset_token = None
    user.reset_token_expiration = None
    db.commit()
    
    return {"message": "Password updated successfully! You can now log in."}

@router.post("/change-password")
def change_password(req: ChangePasswordReq, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not verify_password(req.current_password, current_user.password_hash):
        raise HTTPException(status_code=400, detail="Current password is incorrect.")
    
    current_user.password_hash = hash_password(req.new_password)
    db.commit()
    return {"message": "Password updated successfully"}

@router.delete("/close-account")
def close_account(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        # Avoid circular import by querying directly (or importing inside)
        from app.models import AnalysisHistory
        db.query(AnalysisHistory).filter(AnalysisHistory.user_id == current_user.id).delete()
        db.delete(current_user)
        db.commit()
        return {"message": "Account securely closed and all history wiped."}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to close account properly.")
