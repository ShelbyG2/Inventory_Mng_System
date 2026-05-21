"""
// This file is used to connect to the database \
// and create a session in the database
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core import config

""" CONNECT WITH THE DATABASE """
if config.DATABASE_URL.startswith('sqlite'):
    engine = create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(config.DATABASE_URL)


SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def create_tables():
    Base.metadata.create_all(bind=engine)
""" CONNECT TO THE DATABASE AND MAINTAIN THE LOCAL SESSION """
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
