from typing import AsyncGenerator
import pytest_asyncio

from src.infra.clients.user_items_api import UserItemsAPIClient
from src.infra.clients.restaurant_menu_api import RestaurantMenuAPIClient


@pytest_asyncio.fixture()
async def menu_items_api() -> AsyncGenerator[UserItemsAPIClient, None]:
    client = UserItemsAPIClient(
        base_url="https://menu-processor-api.fly.dev/", timeout=60
    )
    yield client
    await client.client.aclose()


@pytest_asyncio.fixture()
async def restaurant_menu_api() -> AsyncGenerator[RestaurantMenuAPIClient, None]:
    client = RestaurantMenuAPIClient(
        base_url="https://menu-processor-api.fly.dev/", timeout=60
    )
    yield client
    await client.client.aclose()
