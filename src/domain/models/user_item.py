from pydantic import BaseModel


class UserItem(BaseModel):
    item_id: str
    item_name: str
    item_price: float
    restaurant: str
    rating: float
    category: str


class ItemResult(BaseModel):
    item: UserItem
    success: bool
