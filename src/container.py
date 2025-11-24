from fastapi import Depends
from src.domain.services.restaurants.get_restaurant_menu_service import (
    GetRestaurantMenuService,
)
from src.domain.services.user_items.add_user_items_service import AddUserItemsService
from src.domain.use_cases.menu_process_use_case import MenuProcessUseCase
from src.infra.clients.restaurant_menu_api import RestaurantMenuAPIClient
from src.infra.clients.user_items_api import UserItemsAPIClient
from src.infra.services.restaurants.get_restaurant_menu_service import (
    GetRestaurantMenuServiceImpl,
)
from src.infra.services.user_items.add_user_items_service import (
    AddUserItemsServiceImpl,
)
from src.settings import settings


async def restaurant_menu_api() -> RestaurantMenuAPIClient:
    return RestaurantMenuAPIClient(
        base_url=settings.restaurant_menu_api_url, timeout=settings.max_timeout
    )


async def user_items_api() -> UserItemsAPIClient:
    return UserItemsAPIClient(
        base_url=settings.user_items_api_url, timeout=settings.max_timeout
    )


async def get_restaurant_menu_service(
    restaurant_menu_api: RestaurantMenuAPIClient = Depends(restaurant_menu_api),
) -> GetRestaurantMenuService:
    return GetRestaurantMenuServiceImpl(restaurant_menu_api=restaurant_menu_api)


async def get_add_user_items_service(
    user_items_api: UserItemsAPIClient = Depends(user_items_api),
) -> AddUserItemsService:
    return AddUserItemsServiceImpl(user_item_client=user_items_api)


async def menu_process_use_case(
    get_restaurant_menu_service: GetRestaurantMenuService = Depends(
        get_restaurant_menu_service
    ),
    add_user_items_menu_service: AddUserItemsService = Depends(
        get_add_user_items_service
    ),
) -> MenuProcessUseCase:
    return MenuProcessUseCase(
        get_restaurant_menu_service=get_restaurant_menu_service,
        add_user_items_menu_service=add_user_items_menu_service,
    )
