import httpx

from bot.schemas import TutorCreate, StudentCreate


class ApiError(Exception):
    def __init__(self, status_code: int, detail: str):
        self.status_code, self.detai = status_code, detail


class ApiClient:
    def __init__(self, backend_url: str, api_key: str):
        self._client = httpx.AsyncClient(
            base_url=backend_url, headers={"X-Api-Key": api_key}, timeout=10
        )

    async def get_me(self, telegram_id: int):
        response = await self._client.get(
            "/tutors/me", headers={"X-Telegram-Id": str(telegram_id)}
        )
        if response.status_code == 404:
            raise ApiError(response.status_code, response.text)
        return response.json()

    async def create_tutor(self, telegram_id: int, tutor: TutorCreate):
        response = await self._client.post(
            "/tutors/", json=tutor.model_dump(), headers={"X-Telegram-Id": str(telegram_id)}
        )
        if response.status_code == 400:
            raise ApiError(response.status_code, response.text)
        return response.json()

    async def create_student(self, telegram_id: int, student: StudentCreate):
        response = await self._client.post(
            "/students/", json=student.model_dump(), headers={"X-Telegram-Id": str(telegram_id)}
        )
        return response.json()

    async def get_all_students(self, telegram_id: int):
        response = await self._client.get(
            "/students/", headers={"X-Telegram-Id": str(telegram_id)}
        )
        return response.json()

    async def update_student(self, telegram_id: int, student_id: int, student: StudentCreate):
        response = await self._client.put(
            f"/students/{student_id}", json=student.model_dump(), headers={"X-Telegram-Id": str(telegram_id)}
        )
        if response.status_code == 404:
            raise ApiError(response.status_code, response.text)
        return response.json()

    async def delete_student(self, telegram_id: int, student_id: int):
        response = await self._client.delete(
            f"/students/{student_id}", headers={"X-Telegram-Id": str(telegram_id)}
        )
        if response.status_code == 404:
            raise ApiError(response.status_code, response.text)

    async def close(self):
        await self._client.aclose()