import asyncio

import pytest


@pytest.mark.asyncio
async def test_echo():
    async def echo_func(text: str) -> str:
        await asyncio.sleep(0.001)
        return text

    result = await echo_func("test")
    assert result == "test"
