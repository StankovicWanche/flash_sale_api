import hashlib
from datetime import datetime, timedelta, timezone
import jwt
from app.config import settings

def hash_password(password: str) -> str:
    """Takes a plain password and converts it into a secure, scrambled string."""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Compares an entered plain password with the hashed password from the database."""
    return hash_password(plain_password) == hashed_password

def create_access_token(data: dict) -> str:
    """Generates an expiring JSON Web Token (JWT) signature for user sessions."""
    to_encode = data.copy()
    
    # Calculate the expiration time (e.g., 60 minutes from now)
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    # Encode and sign the data package using our secret keys
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt