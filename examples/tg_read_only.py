"""Sanitized example: read Telegram history with Telethon without marking it read.

Credentials come from environment variables, never from code or chat.
"""
import asyncio
import os

from telethon import TelegramClient

API_ID = int(os.environ["TG_API_ID"])          # from https://my.telegram.org
API_HASH = os.environ["TG_API_HASH"]           # never print this
SESSION = os.environ.get("TG_SESSION", "./session/owner")  # never commit session files


def mask_phone(phone: str) -> str:
    """Show only the last two digits in any output."""
    return "*" * max(len(phone) - 2, 0) + phone[-2:]


async def read_recent(chat: str, limit: int = 30) -> None:
    async with TelegramClient(SESSION, API_ID, API_HASH) as client:
        entity = await client.get_entity(chat)
        # get_messages does NOT mark the chat as read.
        # Never call client.send_read_acknowledge(...) or any mark_read helper.
        messages = await client.get_messages(entity, limit=limit)
        for m in reversed(list(messages)):
            print(f"[{m.date:%Y-%m-%d %H:%M}] {(m.message or '').strip()[:200]}")


if __name__ == "__main__":
    asyncio.run(read_recent("@example_chat"))
