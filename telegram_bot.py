import asyncio
from telegram import Bot
from config import Config
import os

async def send_telegram_report(message: str, photo_paths: list = None):
    """Send a report message and photos to a Telegram chat."""
    if not Config.TELEGRAM_TOKEN or not Config.TELEGRAM_CHAT_ID:
        print("Telegram configuration missing. Skipping Telegram notification.")
        return

    try:
        bot = Bot(token=Config.TELEGRAM_TOKEN)
        async with bot:
            await bot.send_message(chat_id=Config.TELEGRAM_CHAT_ID, text=message, parse_mode='Markdown')
            
            for path in photo_paths or []:
                if os.path.exists(path):
                    with open(path, "rb") as f:
                        await bot.send_photo(chat_id=Config.TELEGRAM_CHAT_ID, photo=f)
            
            print("Telegram report sent successfully.")
    except Exception as e:
        print(f"Error sending Telegram report: {e}")

def notify_telegram(message: str, photo_paths: list = None):
    """Synchronous wrapper for sending Telegram reports."""
    asyncio.run(send_telegram_report(message, photo_paths))
