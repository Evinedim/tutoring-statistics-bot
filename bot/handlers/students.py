from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from bot.keyboards import get_student_menu_kb
from bot.api_client import ApiClient
from bot.states import StudentCreate


router = Router()

@router.message(Command("students"))
async def students(message: Message):
    await message.answer("...", reply_markup=get_student_menu_kb())


@router.message(F.text == "Добавить")
async def create_student(message: Message, state: FSMContext):
    await message.answer("Как зовут ученика?")
    await state.set_state(StudentCreate.name)

@router.message(StudentCreate.name, F.text)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("В каком он классе?")
    await state.set_state(StudentCreate.grade)

@router.message(StudentCreate.grade, F.text)
async def get_grade(message: Message, api: ApiClient, state: FSMContext):
    data = await state.get_data()
    name, grade = data["name"], int(message.text)

    await api.create_student(message.from_user.id, name, grade)

    await state.clear()
    await message.answer("Готово. Ученик создан!")


@router.message(F.text == "Мои ученики")
async def create_student(message: Message, api: ApiClient):
    response = await api.get_all_students(message.from_user.id)
    await message.answer(f"{response}")
