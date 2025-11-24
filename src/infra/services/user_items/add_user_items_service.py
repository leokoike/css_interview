import asyncio
from src.domain.models.user_item import ItemResult, UserItem
from src.domain.services.user_items.add_user_items_service import AddUserItemsService
from src.infra.clients.response.user_item_response_model import UserItemResponseModel
from src.infra.clients.user_items_api import UserItemsAPIClient


class AddUserItemsServiceImpl(AddUserItemsService):
    def __init__(self, user_item_client: UserItemsAPIClient):
        self.user_item_client = user_item_client
        super().__init__()

    async def execute(self, user_id: str, items: list[UserItem]) -> list[ItemResult]:
        """Adds items for a specific user.

        Args:
            user_id (str): user identifier
            items (list[UserItem]): Items to be added for the user
        Returns:
            list[ItemResult]: Result of added user items
        """
        values: list[UserItemResponseModel] = await asyncio.gather(
            *[
                self.user_item_client.add_items(item=item, user_id=user_id)
                for item in items
            ]
        )
        return [ItemResult(item=value.item, success=value.created) for value in values]
