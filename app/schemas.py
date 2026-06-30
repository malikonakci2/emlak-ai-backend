from pydantic import BaseModel

class ListingCreate(BaseModel):
    title: str
    price: float
    city: str
    description: str

class ListingOut(BaseModel):
    id: int
    title: str
    price: float
    city: str
    description: str

    class Config:
        from_attributes = True