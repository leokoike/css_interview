from src.infra.clients.base_client import BaseClient
from src.infra.clients.response.restaurant_response_model import RestaurantResponseModel
from src.domain.models.restaurant import Restaurant


class RestaurantMenuAPIClient(BaseClient):
    def __init__(self, base_url: str, timeout: int = 60):
        super().__init__(base_url=base_url, timeout=timeout, retries=3)

    async def get_restaurants(self) -> list[Restaurant]:
        response = await self.client.get("/restaurants")
        response.raise_for_status()
        restaurants_data = response.json()
        return [Restaurant(**data) for data in restaurants_data]

    async def get_restaurant_menu(
        self, restaurant_code: str
    ) -> RestaurantResponseModel:
        try:
            response = await self.client.get(f"/restaurants/{restaurant_code}")
            response.raise_for_status()
        except Exception:
            return RestaurantResponseModel(
                status_code=500,
                data=None,
            )
        return RestaurantResponseModel(**response.json())
