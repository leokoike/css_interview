from src.domain.models.user_item import UserItem
from src.infra.clients.base_client import BaseClient
from src.infra.clients.response.user_item_response_model import (
    DeleteItemsResponseModel,
    UserItemResponseModel,
)


class UserItemsAPIClient(BaseClient):
    def __init__(self, base_url: str, timeout: int = 60):
        super().__init__(base_url=base_url, timeout=timeout, retries=3)

    async def get_items(self, user_id: str) -> list[UserItem]:
        response = await self.client.get(f"/{user_id}/items")
        response.raise_for_status()
        items_data = response.json()
        return [UserItem(**data) for data in items_data]

    async def add_items(self, item: UserItem, user_id: str) -> UserItemResponseModel:
        try:
            print(
                f"Adding item {item.item_id} {item.item_name} from {item.restaurant} to storage"
            )
            response = await self.client.post(
                f"/{user_id}/items", json=item.model_dump()
            )
            response.raise_for_status()
            if response.status_code == 200:
                json = response.json()
                result = UserItemResponseModel(
                    created=json["created"], error=json["error"], item=item
                )
                if not result.created:
                    raise Exception(f"Failed to add item: {result.error}")
                print(
                    f"Added item {item.item_id} {item.item_name} from {item.restaurant} to storage"
                )
                return result
            else:
                raise Exception("Failed to add item")
        except Exception as e:
            print(f"Error adding item: {e}")
            return UserItemResponseModel(
                created=False,
                error=str(e) or None,
                item=item,
            )

    async def delete_items(self, user_id: str) -> DeleteItemsResponseModel:
        response = await self.client.delete(f"/{user_id}/items")
        response.raise_for_status()
        return DeleteItemsResponseModel(**response.json())
