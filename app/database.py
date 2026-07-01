# Import the main Redis connection Client kit
import redis
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# We import a single settings object for building
# This pulls the DATABASE_URL string ("sqlite:///./flash_sale.db") out of our .env file
from app.config import settings

# Create the connection engine.
# "connect_args={'check_same_thread': False}" is a mandatory settings only for SQlite.
# It tells SQlite that multiple: 
# API requests are allowed to safely read/write to the database file at the same time
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})

# 3. Create a Session factory. 
# Think of this like an assembly line that spits out quick database transactions.
# autocommit=False ensures database changes aren't final until we explicitly say "commit".
# autoflush=False stops the database from guessing and saving changes before we are ready.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the Base tracking class.
# When we build our database tables later, this class will act as the master controller mapping our Python variables to database columns.
Base = declarative_base()

# Establish a connection to your local Redis server instance running on default port 6379
# decode_responses=True converts raw bytes automatically into clean Python strings
redis_client = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)