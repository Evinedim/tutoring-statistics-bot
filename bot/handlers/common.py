from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from bot.api_client import ApiError, ApiClient
from bot.states import Registration


router = Router()

@router.message(Command("start"))
async def start(message: Message, api: ApiClient, state: FSMContext):
    try:
        response = await api.get_me(message.from_user.id)
        await message.answer(f"Привет, {response["name"]}!")
    except ApiError as e:
        if e.status_code == 404:
            await message.answer("Вы не зарегистрированы. Давайте зарегистрируемся.")
            await message.answer("Как вас зовут?")
            await state.set_state(Registration.name)
        else:
            await message.answer("Произошла ошибка сервера. Попробуйте позже.")
            raise e

@router.message(Registration.name, F.text)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Какой предмет вы преподаёте?")
    await state.set_state(Registration.discipline)

@router.message(Registration.discipline, F.text)
async def get_discipline(message: Message, state: FSMContext, api: ApiClient):
    data = await state.get_data()
    name, discipline = data["name"], message.text

    await api.create_tutor(message.from_user.id, name, discipline)

    await state.clear()
    await message.answer(f"Готово. Вы зарегистрированы!")