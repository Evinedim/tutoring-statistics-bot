from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from pydantic import ValidationError

from bot.keyboards import (
    get_student_menu_kb, StudentCallback, get_students_inline_kb, get_process_student_inline_kb
)
from bot.api_client import ApiClient
from bot.states import StudentCreate, StudentUpdate
from bot.schemas import StudentCreate as Student


router = Router()

@router.message(Command("students"))
async def students(message: Message):
    await message.answer("...", reply_markup=get_student_menu_kb())


@router.message(F.text == "Добавить ученика")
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
        student = Student(name=data["name"], grade=message.text)
        await api.create_student(message.from_user.id, student)
        await message.answer("Ученик создан.")
    except ValidationError:
        await message.answer("Данные введены некорретно! Попробуйте ещё раз.")

    await state.clear()


@router.message(F.text == "Мои ученики")
async def get_all_student(message: Message, api: ApiClient):
    response = await api.get_all_students(message.from_user.id)
    await message.answer("Ученики", reply_markup=get_students_inline_kb(response))


@router.callback_query(StudentCallback.filter(F.action == "process_student"))
async def student_click(callback: CallbackQuery, callback_data: StudentCallback):
    student_id = callback_data.id

    for row in callback.message.reply_markup.inline_keyboard:
        for button in row:
            if callback.data == button.callback_data:
                student = button.text

    await callback.message.answer(
        "...", 
        reply_markup=get_process_student_inline_kb(student_id)
    )
    await callback.answer()

    if callback.message:
        await callback.message.edit_text(student)


@router.callback_query(StudentCallback.filter(F.action == "delete_student"))
async def delete_student(callback: CallbackQuery, callback_data: StudentCallback, api: ApiClient):
    student_id = callback_data.id

    await api.delete_student(callback.from_user.id, student_id)
    await callback.answer()

    if callback.message:
        await callback.message.edit_text("Ученик удалён.")


@router.callback_query(StudentCallback.filter(F.action == "change_student"))
async def change_student(callback: CallbackQuery, callback_data: StudentCallback, state: FSMContext):
    await state.update_data(student_id=callback_data.id)

    await callback.answer()

    if callback.message:
        await callback.message.edit_text("Как зовут ученика?")
        await state.set_state(StudentUpdate.name)

@router.message(StudentUpdate.name, F.text)
async def update_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("В каком он классе?")
    await state.set_state(StudentUpdate.grade)

@router.message(StudentUpdate.grade, F.text)
async def update_grade(message: Message, api: ApiClient, state: FSMContext):
    data = await state.get_data()

    try:
        student = Student(name=data["name"], grade=message.text)
        await api.update_student(message.from_user.id, data["student_id"], student)
        await message.answer("Ученик изменён.")
    except ValidationError:
        await message.answer("Данные введены некорретно! Попробуйте ещё раз.")
        
    await state.clear()