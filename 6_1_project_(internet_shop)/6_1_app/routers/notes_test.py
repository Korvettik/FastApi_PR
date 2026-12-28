from fastapi import APIRouter


# Создаём маршрутизатор для заметок
notes_router = APIRouter(
    prefix="/notes",
    tags=["notes"],
)


@notes_router.get("/")
async def get_all_notes():
    """
    Возвращает список всех заметок.
    """
    return "Notes API is working"

