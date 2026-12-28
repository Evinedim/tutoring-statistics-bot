from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from pydantic import ValidationError

from bot.keyboards import get_student_menu_kb
from bot.api_client import ApiClient, ApiError
from bot.states import StudentCreate, StudentDelete
from bot.schemas import StudentCreate as Student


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

    try:
        student = Student(
            name=data["name"], grade=message.text
        )
        await api.create_student(message.from_user.id, student)
        await message.answer("Готово. Ученик создан!")
    except ValidationError:
        await message.answer("Данные введены некорретно! Попробуйте ещё раз.")

    await state.clear()


@router.message(F.text == "Мои ученики")
async def get_all_student(message: Message, api: ApiClient):
    response = await api.get_all_students(message.from_user.id)
    await message.answer(f"{response}")


@router.message(F.text == "Удалить")
async def delete_student(message: Message, state: FSMContext):
    await message.answer("Какой ID у ученика?")
    await state.set_state(StudentDelete.id)

@router.message(StudentDelete.id, F.text)
async def get_id(message: Message, api: ApiClient, state: FSMContext):
    try:
        student_id = int(message.text)
        await api.delete_student(message.from_user.id, student_id)
        await message.answer(f"Ученик с ID = {student_id} удалён.")
    except (ValueError, ApiError):
        await message.answer("Данные введены некорретно! Попробуйте ещё раз.")

    await state.clear()