import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "default")

bot = Bot(token=BOT_TOKEN)

dp = Dispatcher()


@dp.message()
async def echo(message: Message) -> None:
    answer_msg = message.text if message.text is not None else "empty message"
    await message.answer(answer_msg)


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
