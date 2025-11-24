from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )
    restaurant_menu_api_url: str
    user_items_api_url: str
    max_timeout: int = 60


settings = Settings()
