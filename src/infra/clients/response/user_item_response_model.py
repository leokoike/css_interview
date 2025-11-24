from typing import Optional
from pydantic import BaseModel

from src.domain.models.user_item import UserItem


class UserItemResponseModel(BaseModel):
    created: bool
    error: Optional[str]
    item: UserItem


class DeleteItemsResponseModel(BaseModel):
    success: bool
    error: str
