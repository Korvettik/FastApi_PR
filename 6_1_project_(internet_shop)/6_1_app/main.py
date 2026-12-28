# Точка входа приложения

"""
 FastAPI предоставляет метод include_router, который позволяет подключать маршруты, 
 определённые с помощью APIRouter, к главному экземпляру FastAPI
"""

from fastapi import FastAPI

from routers import categories, products, notes_test


# Создаём приложение FastAPI
app = FastAPI(
    title="FastAPI Интернет-магазин",
    version="0.1.0",
)

# Подключаем маршруты категорий
app.include_router(categories.categories_router)
# т.е. после данной строки в app становятся доступны все маршруты ресурсов,
#  описанные в categories.py за router (например, GET /categories/, POST /categories/, и т.д.)

app.include_router(products.products_router)

app.include_router(notes_test.notes_router)


# Корневой эндпоинт для проверки (а здесь свой обычный маршрут, не пересекающийся с /categories)
@app.get("/")
async def root():
    """
    Корневой маршрут, подтверждающий, что API работает.
    """
    return {"message": "Добро пожаловать в API интернет-магазина!"}




if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="main:app",  # Экземпляр app — это точка входа для маршрутов и middleware
                host="127.0.0.1",
                port=8000,
                reload=True
                )