from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_student_menu_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Мои ученики")
            ],
            [
                KeyboardButton(text="Добавить"), 
                KeyboardButton(text="Удалить"), 
                KeyboardButton(text="Изменить")
            ],
        ],
        resize_keyboard=True
    )