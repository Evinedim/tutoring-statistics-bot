import asyncio
from aiogram import Bot, Dispatcher

from config import settings
from bot.api_client import ApiClient
from bot.handlers import common, students


async def main():
    api = ApiClient(settings.backend_url, settings.api_key)

    dp = Dispatcher(api=api)
    dp.include_router(common.router)
    dp.include_router(students.router)

    bot = Bot(token=settings.bot_token)
    
    try:
        await dp.start_polling(bot)
    finally:
        await api.close()

if __name__ == "__main__":
    asyncio.run(main())