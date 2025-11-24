from src.domain.models.restaurant import Restaurant
from src.domain.services.restaurants.get_restaurant_menu_service import (
    GetRestaurantMenuService,
)
from src.infra.clients.restaurant_menu_api import RestaurantMenuAPIClient


class GetRestaurantMenuServiceImpl(GetRestaurantMenuService):
    def __init__(self, restaurant_menu_api: RestaurantMenuAPIClient):
        self.restaurant_menu_api = restaurant_menu_api
        super().__init__()

    async def execute(self, restaurant_id: str) -> Restaurant:
        """Retrieves the menu for a specific restaurant.

        Args:
            restaurant_id (str): restaurant identifier

        Returns:
            Restaurant: restaurant data
        """
        response_model = await self.restaurant_menu_api.get_restaurant_menu(
            restaurant_id
        )

        return response_model.data
