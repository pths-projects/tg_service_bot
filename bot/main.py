import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
load_dotenv()

BOT_TOKEN=os.getenv("BOT_TOKEN")

bot=Bot(token=BOT_TOKEN)

dp=Dispatcher()

@dp.message()

async def echo(message):
    await message.answer(message.text)

async def main():
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())
