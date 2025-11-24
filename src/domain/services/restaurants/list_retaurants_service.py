from abc import ABC

from src.domain.models.restaurant import Restaurant


class ListRestaurantsService(ABC):
    async def execute(self) -> list[Restaurant]:
        """List all available restaurants

        Returns:
            list[Restaurant]: Restaurants data
        """
        raise NotImplementedError
