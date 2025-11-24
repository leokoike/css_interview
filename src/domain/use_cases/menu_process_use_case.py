import asyncio
import random
from src.domain.models.restaurant import Restaurant

from src.domain.models.user_item import ItemResult, UserItem
from src.domain.services.restaurants.get_restaurant_menu_service import (
    GetRestaurantMenuService,
)
from src.domain.services.user_items.add_user_items_service import AddUserItemsService


class MenuProcessUseCase:
    def __init__(
        self,
        get_restaurant_menu_service: GetRestaurantMenuService,
        add_user_items_menu_service: AddUserItemsService,
    ):
        self.get_restaurant_menu_service = get_restaurant_menu_service
        self.add_user_items_menu_service = add_user_items_menu_service

    async def execute(
        self, user_id: int, restaurant_ids: list[str]
    ) -> list[tuple[Restaurant, list[ItemResult]]]:
        result = await asyncio.gather(
            *[
                self._fetch_and_store_menu(user_id=str(user_id), restaurant_id=rid)
                for rid in restaurant_ids
            ]
        )
        return result

    async def _fetch_and_store_menu(
        self, user_id: str, restaurant_id: str
    ) -> tuple[Restaurant, list[ItemResult]]:
        """First fetch restaurant menu and assign items to user.

        Args:
            user_id (str): user identifier
            restaurant_id (str): restaurant identifier

        Returns:
            list[ItemResult]: result of adding items to user
        """
        print(f"Getting menu {restaurant_id}")
        restaurant = await self.get_restaurant_menu_service.execute(restaurant_id)
        print(f"Loaded menu: {restaurant.code} - {restaurant.name}")
        user_items = self._pick_items_from_restaurant(restaurant=restaurant)
        result = await self.add_user_items_menu_service.execute(user_id, user_items)
        return (restaurant, result)

    def _pick_items_from_restaurant(self, restaurant: Restaurant) -> list[UserItem]:
        items = []
        for menu in restaurant.menus:
            for category in menu.menu_categories:
                for product in category.products:
                    for product_variant in product.product_variations:
                        items.append(
                            UserItem(
                                item_id=str(product_variant.id),
                                item_name=product_variant.name or "",
                                item_price=product_variant.price,
                                rating=random.choice([1, 2, 3, 4, 5]),
                                category=category.name,
                                restaurant=restaurant.name,
                            )
                        )
        return items
