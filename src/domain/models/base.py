from typing import Optional
from pydantic import BaseModel


class Base(BaseModel):
    id: int
    code: str
    name: Optional[str]
    description: Optional[str] = None
