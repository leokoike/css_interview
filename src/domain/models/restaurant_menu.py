from src.domain.models.base import Base


class ProductVariation(Base):
    price: float
    is_vegetarian: bool


class MenuProduct(Base):
    product_variations: list[ProductVariation]


class MenuCategory(Base):
    products: list[MenuProduct]


class RestaurantMenu(Base):
    menu_categories: list[MenuCategory]
