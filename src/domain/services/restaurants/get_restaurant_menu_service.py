from abc import ABC

from src.domain.models.restaurant import Restaurant


class GetRestaurantMenuService(ABC):
    async def execute(self, restaurant_id: str) -> Restaurant:
        """Retrieves the menu for a specific restaurant.
        Args:
            restaurant_id (str): restaurant identifier
        Returns:
            RestaurantMenu: Menu options from a restaurant
        """
        raise NotImplementedError
