import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("postgresql://estate_db_lozo_user:bMObB5iEDoAmN1xpgypRvqMHfILx9wao@dpg-d9206ertqb8s73b4krjg-a.oregon-postgres.render.com/estate_db_lozo")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()