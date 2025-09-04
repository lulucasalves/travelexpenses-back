from pydantic import BaseModel
from typing import Optional


class ChangeUserRequestSchema(BaseModel):
    main_currency: Optional[int] = None
