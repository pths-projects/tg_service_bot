import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
load_dotenv()

BOT_TOKEN=os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

logger=logging.getLogger(__name__)

bot=Bot(token=BOT_TOKEN)

dp=Dispatcher()

@dp.message()

async def echo(message):
    await message.answer(message.text)

async def main():
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())
