from abc import ABC
from src.domain.models.user_item import UserItem


class GetUserItemsService(ABC):
    async def execute(self, user_id: str) -> list[UserItem]:
        """Retrieves items for a specific user.
        Args:
            user_id (str): user identifier
        Returns:
            list[UserItem]: Items associated with the user
        """
        raise NotImplementedError
