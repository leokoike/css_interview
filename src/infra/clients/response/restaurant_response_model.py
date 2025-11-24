from typing import Optional
from pydantic import BaseModel

from src.domain.models.restaurant import Restaurant


class RestaurantResponseModel(BaseModel):
    status_code: int
    data: Optional[Restaurant]
