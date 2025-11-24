import pytest

from src.infra.clients.restaurant_menu_api import RestaurantMenuAPIClient

pytestmark = pytest.mark.asyncio


async def test_get_all_restaurants(restaurant_menu_api: RestaurantMenuAPIClient):
    restaurants = await restaurant_menu_api.get_restaurants()
    assert len(restaurants) > 0


async def test_find_restaurant_menu(restaurant_menu_api: RestaurantMenuAPIClient):
    restaurant_code = "b2bi"
    restaurant_menu = await restaurant_menu_api.get_restaurant_menu(restaurant_code)
    assert restaurant_menu.status_code == 200


async def test_not_found_restaurant_menu(restaurant_menu_api: RestaurantMenuAPIClient):
    restaurant_code = "non_existent_code"
    restaurant_menu = await restaurant_menu_api.get_restaurant_menu(restaurant_code)
    assert restaurant_menu.status_code != 200
