from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

app = FastAPI()

@app.post("/listings")
def create_listing(listing: schemas.ListingCreate, db: Session = Depends(get_db)):
    new_listing = models.Listing(**listing.dict())
    db.add(new_listing)
    db.commit()
    db.refresh(new_listing)
    return new_listing


@app.get("/listings")
def get_listings(db: Session = Depends(get_db)):
    return db.query(models.Listing).all()