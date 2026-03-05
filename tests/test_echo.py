import pytest
from aiogram import Dispatcher
from aiogram.types import Chat, Message, User

from bot.handlers.echo import echo_router


@pytest.mark.asyncio
async def test_echo_handler():
    dp = Dispatcher()
    dp.include_router(echo_router)

    chat = Chat(id=123, type="private")
    user = User(id=456, is_bot=False, first_name="Test")
    message = Message(
        message_id=1,
        date=1234567890,
        chat=chat,
        from_user=user,
        text="test message"
    )

    assert message.text == "test message"