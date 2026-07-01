# Import core structural mapping types from SQLAlchemy's modern ORM module
from sqlalchemy.orm import Mapped, mapped_column, relationship
# Import foreign key mechanics to link rows between separate tables
from sqlalchemy import ForeignKey
# Import our base tracking tracker class from database.py so tables register correctly
from app.database import Base

# --- USER TABLE DATABASE MODEL ---
# This class defines your user profiles with strict modern type hints
class User(Base):
    # This string explicitly names the table row group inside our SQLite file
    __tablename__ = "users"

    # Mapped[int] explicitly tells Pylance this field evaluates strictly to a real Python integer
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    # Mapped[str] explicitly tells Pylance this field evaluates strictly to a text string
    username: Mapped[str] = mapped_column(unique=True, index=True, nullable=False)
    # Stores our encrypted password hash as a strict text string data type
    hashed_password: Mapped[str] = mapped_column(nullable=False)


# --- PRODUCT TABLE DATABASE MODEL ---
# This class defines your storefront item inventory with strict modern type hints
class Product(Base):
    # This string explicitly names the table row group for products inside our SQLite file
    __tablename__ = "products"

    # Pylance will now instantly know this ID is a regular Python integer property
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    # The display name of the item stored as a clean text property row
    name: Mapped[str] = mapped_column(nullable=False)
    # An optional descriptive text section providing details about the product features
    description: Mapped[str | None] = mapped_column(nullable=True)
    # Pylance will now instantly know this price is a standard Python floating-point decimal
    price: Mapped[float] = mapped_column(nullable=False)
    # Pylance will now instantly know this stock property accepts and outputs a pure python int
    stock: Mapped[int] = mapped_column(nullable=False)


# --- ORDER TABLE DATABASE MODEL ---
# This class documents your final store transactions with strict modern type hints
class Order(Base):
    # This string explicitly names the table row group for orders inside our SQLite file
    __tablename__ = "orders"

    # Unique identification transaction number assigned automatically to each receipt row
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    # A link tracking exactly which product ID was bought from the products table
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False)
    # A link tracking exactly which user ID placed this specific order from the users table
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    # Records the exact quantity count of items purchased as a pure Python integer
    quantity: Mapped[int] = mapped_column(nullable=False)
    # Records the final total cost calculated for this receipt as a pure Python float
    total_price: Mapped[float] = mapped_column(nullable=False)