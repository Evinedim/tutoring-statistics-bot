import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

from config import settings
from bot.api_client import ApiError, ApiClient


api = ApiClient(settings.backend_url, settings.api_key)
dp = Dispatcher(api=api)

@dp.message(Command("start"))
async def start(message: Message, api: ApiClient):
    try:
        response = await api.get_me(message.from_user.id)
        await message.answer(f"Привет, {response.name}!")
    except ApiError as e:
        if e.status_code == 404:
            await message.answer(f"Вы не зарегистрированы. Давайте зарегистрируемся.")
        else:
            await message.answer("Произошла ошибка сервера. Попробуйте позже.")
            raise e

async def main():
    bot = Bot(token=settings.bot_token)
    try:
        await dp.start_polling(bot)
    finally:
        await api.close()

if __name__ == "__main__":
    asyncio.run(main())