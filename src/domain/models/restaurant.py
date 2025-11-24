from typing import Optional
from pydantic import BaseModel

from src.domain.models.restaurant_menu import RestaurantMenu


class Restaurant(BaseModel):
    id: Optional[int]
    code: str
    name: Optional[str]
    description: Optional[str]
    rating: Optional[int]
    menus: Optional[list[RestaurantMenu]]
