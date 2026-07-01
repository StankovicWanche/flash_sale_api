# Import BaseModel, Field, and ConfigDict from Pydantic's core toolkit
from pydantic import BaseModel, Field, ConfigDict

# --- 2. USER SCHEMAS ---
# This handles data validation for incoming registration requests
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6)

# This handles data validation for outgoing responses
class UserResponse(BaseModel):
    id: int
    username: str

    # This modern line replaces 'class Config:' and removes the warning!
    model_config = ConfigDict(from_attributes=True)

# This handles the OAuth2-compatible token format
class Token(BaseModel):
    access_token: str
    token_type: str


# --- 3. PRODUCT SCHEMAS ---
# This handles data validation for incoming product creations
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    price: float = Field(..., gt=0)  # Price must be strictly greater than 0
    stock: int = Field(..., ge=0)   # Stock cannot be negative

# This handles data validation for outgoing product responses
class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    stock: int

    model_config = ConfigDict(from_attributes=True)


# --- 4. ORDER SCHEMAS ---
# This handles data validation for incoming purchase requests
class OrderCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0, le=5)  # Enforce a purchase limit per user (e.g., max 5)

# This handles data validation for outgoing transaction receipts
class OrderResponse(BaseModel):
    id: int
    product_id: int
    user_id: int
    quantity: int
    total_price: float

    # Standard modern configuration layout
    model_config = ConfigDict(from_attributes=True)