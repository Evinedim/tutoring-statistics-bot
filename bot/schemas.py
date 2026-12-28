from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class TutorCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя репетитора (2-50 символов)")
    discipline: str = Field(..., min_length=2, max_length=50, description="Название преподаваемой дисциплины")


class StudentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя ученика (2-50 символов)")
    grade: int = Field(..., ge=1, le=11, description="Класс ученика (от 1 до 11)")


class LessonCreate(BaseModel):
    lesson_date: date = Field(..., description="Дата занятия")
    duration: int = Field(..., description="Длительность занятия в минутах")
    price: Decimal = Field(..., gt=0, decimal_places=2, description="Цена занятия")
    lessons_done: int = Field(..., description="Количество занятий, проведённых по абонементу")
    lessons_total: int = Field(..., description="Количество занятий в абонементе")