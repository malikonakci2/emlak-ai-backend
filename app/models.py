from sqlalchemy import Column, Integer, String, Float, Text
from app.database import Base

class Listing(Base):
    __tablename__ = "listings"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    price = Column(Float)
    city = Column(String, index=True)
    description = Column(Text)
    image_url = Column(String, nullable=True)