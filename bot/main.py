import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.types import Message

from bot.settings import app_settings

logger = logging.getLogger("bot.main")

bot = Bot(token=app_settings.telegram_token)

dp = Dispatcher()


@dp.message()
async def echo(message: Message) -> None:
    answer_msg = message.text if message.text is not None else "empty message"
    await message.answer(answer_msg)


async def main() -> None:
    logger.debug("Starting bot")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as err:
        logger.exception("Bot stopped due to an error: %s", err)
