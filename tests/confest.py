import pytest
from aiogram import Bot, Dispatcher

from bot.config import BOT_TOKEN


@pytest.fixture
def bot():
    return Bot(token=BOT_TOKEN)

@pytest.fixture
def dp():
    return Dispatcher()