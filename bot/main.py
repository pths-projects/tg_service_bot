import asyncio
import logging

from aiogram import Bot, Dispatcher

from bot.handlers.echo import echo_router
from bot.settings import app_settings

logger = logging.getLogger("bot.main")


async def main() -> None:
    bot = Bot(token=app_settings.telegram_token)
    dp = Dispatcher()

    dp.include_router(echo_router)

    logger.info("Bot started")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        logger.info("Bot stopped")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as err:
        logger.exception("Bot stopped due to an error: %s", err)
