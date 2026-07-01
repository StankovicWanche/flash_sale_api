import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.config import settings
from app.database import SessionLocal
from app.models import User

# 1. This tells FastAPI to look for the "Authorization: Bearer <token>" header in incoming requests
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# 2. This opens and closes database connections safely
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 3. This is our Security Guard function
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    
    # We prepare an error message in case the token is fake or expired
    invalid_token_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Your access token is invalid or expired.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # We decode the token using our secret key
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        
        # Extract the subject (username) from the token payload.
        # We use 'str | None' because the key might be missing, which Pylance checks for.
        username: str | None = payload.get("sub")
        
        # Fail immediately if the token payload is missing the username field
        if username is None:
            raise invalid_token_error
            
    except jwt.PyJWTError:
        # If the token was tampered with, jwt will crash, and we catch it here
        raise invalid_token_error
        
    # We look up the username in our SQLite database
    user = db.query(User).filter(User.username == username).first()
    
    # If the user doesn't exist in our records, deny access
    if user is None:
        raise invalid_token_error
        
    # If everything is perfect, return the logged-in user details!
    return user