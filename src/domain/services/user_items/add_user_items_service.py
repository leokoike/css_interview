from abc import ABC
from src.domain.models.user_item import ItemResult, UserItem


class AddUserItemsService(ABC):
    async def execute(self, user_id: str, items: list[UserItem]) -> list[ItemResult]:
        """Adds items for a specific user.

        Args:
            user_id (str): user identifier
            items (list[UserItem]): Items to be added for the user
        Returns:
            list[ItemResult]: Added user items
        """
        raise NotImplementedError
