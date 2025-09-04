from pydantic import BaseModel
from typing import Optional


class CreateExpenseRequestSchema(BaseModel):
    amount: float
    date: str
    description: str
    travel_id: int


class ChangeExpenseRequestSchema(BaseModel):
    amount: Optional[float] = None
    date: Optional[str] = None
    description: Optional[str] = None
