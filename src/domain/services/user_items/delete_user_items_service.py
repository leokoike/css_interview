from abc import ABC


class DeleteUserItemsService(ABC):
    async def execute(self, user_id: str) -> bool:
        """Delete all items for a specific user.

        Args:
            user_id (str): user identifier

        Returns:
            bool: Indicates whether the deletion was successful
        """
        raise NotImplementedError
