from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os



load_dotenv()

Database_url = os.getenv("DATABASE_URL")

engine = create_engine(Database_url)

sessionlocal = sessionmaker(
    autocommit = False,
    autoflush=False,
    bind = engine

)

Base = declarative_base()

""" 
- create_engine() - connects Python to MySQL.
- SessionLocal - creates database sessions.
- Base - parent class for database models.
- load_dotenv() - loads environment variables from .env.
"""