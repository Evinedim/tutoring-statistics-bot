from aiogram.fsm.state import State, StatesGroup


class Registration(StatesGroup):
    name = State()
    discipline = State()


class StudentCreate(StatesGroup):
    name = State()
    grade = State()

class StudentUpdate(StatesGroup):
    name = State()
    grade = State()