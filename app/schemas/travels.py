from pydantic import BaseModel
from typing import Optional


class CreateTravelRequestSchema(BaseModel):
    name: str
    start_date: str
    end_date: str
    budget: float
    currency: int


class ChangeTravelRequestSchema(BaseModel):
    name: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    budget: Optional[float] = None
    currency: Optional[int] = None
