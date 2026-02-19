from pydantic import Field
from pydantic_settings import BaseSettings

from bot.settings.base import create_config_dict


class AppSettings(BaseSettings):
    logger_level: str = Field(description="Уровень логирования", default="DEBUG")
    telegram_token: str = Field(description="Токен бота в Telegram", default="")

    model_config = create_config_dict(env_prefix="APP_")


app_settings = AppSettings()
