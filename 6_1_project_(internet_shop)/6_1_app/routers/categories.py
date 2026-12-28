# Маршруты для категорий

from fastapi import APIRouter


"""
APIRouter – это инструмент FastAPI для создания подгрупп маршрутов.
Вы определяете маршруты в отдельном файле (например, category.py), а затем подключаете их к основному приложению. 
Это похоже на Blueprints в Flask или подмодули в Express.js.

Основные параметры APIRouter:

prefix: Строка, добавляемая к началу всех маршрутов (например, /categories).
tags: Список строк для группировки эндпоинтов в документации.
dependencies: Список зависимостей (например, проверка токена JWT), применяемых ко всем маршрутам.
responses: Общие ответы (например, коды ошибок) для всех маршрутов.
include_in_schema: Логическое значение, указывающее, включать ли маршруты в документацию (по умолчанию True).
"""


# Создаём маршрутизатор с префиксом и тегом
categories_router = APIRouter(
    prefix="/categories",  # Все эндпоинты в этом файле начинаются с /categories
    tags=["categories"],  # В Swagger UI эти эндпоинты будут сгруппированы под заголовком "categories"
)


@categories_router.get("/")  # станет /categories/
async def get_all_categories():
    # Строки документации (в тройных кавычках) отображаются в Swagger UI, 
    # помогая другим разработчикам понять назначение эндпоинта
    """
    Возвращает список всех категорий товаров.
    """
    return {"message": "Список всех категорий (заглушка)"}


@categories_router.post("/")
async def create_category():
    """
    Создаёт новую категорию.
    """
    return {"message": "Категория создана (заглушка)"}


@categories_router.put("/{category_id}")
async def update_category(category_id: int):
    """
    Обновляет категорию по её ID.
    """
    return {"message": f"Категория с ID {category_id} обновлена (заглушка)"}


@categories_router.delete("/{category_id}")
async def delete_category(category_id: int):
    """
    Удаляет категорию по её ID.
    """
    return {"message": f"Категория с ID {category_id} удалена (заглушка)"}