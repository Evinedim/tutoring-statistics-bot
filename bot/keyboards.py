from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters.callback_data import CallbackData


def get_student_menu_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Мои ученики")],
            [KeyboardButton(text="Добавить ученика")],
        ],
        resize_keyboard=True
    )


class StudentCallback(CallbackData, prefix="student"):
    id: int
    action: str

def get_students_inline_kb(students: list) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=f"{student['name']} ({student['grade']} кл.)", 
                    callback_data=StudentCallback(id=student["id"], action="process_student").pack()
                )
            ] 
            for student in students
        ]
    )

def get_process_student_inline_kb(student_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Добавить занятие", 
                    callback_data=StudentCallback(id=student_id, action="add_lesson").pack()
                )
            ],
            [
                InlineKeyboardButton(
                    text="Изменить", 
                    callback_data=StudentCallback(id=student_id, action="change_student").pack()
                )
            ],
            [
                InlineKeyboardButton(
                    text="Удалить", 
                    callback_data=StudentCallback(id=student_id, action="delete_student").pack()
                )
            ]
        ]
    )