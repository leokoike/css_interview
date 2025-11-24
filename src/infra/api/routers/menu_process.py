from fastapi import APIRouter, Depends
from pydantic import BaseModel

from src.container import menu_process_use_case
from src.domain.use_cases.menu_process_use_case import MenuProcessUseCase


router = APIRouter(prefix="/menu_process")


class ProcessMenu(BaseModel):
    restaurant_ids: list[str]


@router.post("/{user_id}")
async def process_menu(
    user_id: int,
    process_menu: ProcessMenu,
    menu_process_use_case: MenuProcessUseCase = Depends(menu_process_use_case),
):
    return await menu_process_use_case.execute(
        user_id=user_id, restaurant_ids=process_menu.restaurant_ids
    )
