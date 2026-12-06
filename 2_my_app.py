from fastapi import FastAPI, Path, Query, HTTPException
from typing import Annotated

from starlette.middleware import Middleware
from starlette.middleware.base import BaseHTTPMiddleware

# для логирования
class CustomMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        return response

app = FastAPI(
    title="My FASTAPI Project",  # для документации
    #docs_url=None,  # отключить показ документации Swagger UI  /docs    ---- Swagger
    #redoc_url=None,  # отключить показ документации Redoc UI   /redoc    ---- Redoc
    # openapi_url = None  # отключить показ OpenApi сырых данных  /openapi.json
    #openapi_url="/api/v1/openapi.json",  # поменяли со стандартного /openapi.json

    summary="My CRUD application.",
    description="The CRUD application supports **writing**, *reading*, updating, and deleting posts.",
    version="0.0.1",  # скорее версия сборки всех рукописных эндпоинтов

    openapi_tags=[{"name": "users", "description": "User operations"}],  # группировка маршрутов по тегам типа @app.get("/users/", tags=["users"])


    debug=True,  # Если установить debug=True, сервер будет возвращать подробные сообщения об ошибках, что удобно для разработки, но в продакшене
    # лучше оставить значение False, чтобы избежать утечки чувствительной информации
    # default_response_class=HTMLResponse,  # формат ответов по умолчанию JSON,  можно поменять на HTML страницы

    servers=[
        {"url": "https://stag.example.com", "description": "Staging"},
        {"url": "https://prod.example.com", "description": "Production"}
    ],  # адреса для серверов окружений

    redirect_slashes=True,  # /items будет перенаправлен на /items/  ВКЛЮЧЕНО по умолчанию

    swagger_ui_oauth2_redirect_url="/custom-oauth-redirect",  # перенаправление пути авторизации OAuth2 с /docs/oauth2-redirect
    swagger_ui_init_oauth={"clientId": "your-client-id"},  # настроить параметры OAuth2 для кнопки "Authorize" в Swagger UI, например, указав clientId


    middleware=[Middleware(CustomMiddleware)],  # Промежуточное программное обеспечение

    # Контактная информация для API
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT"
    },
    terms_of_service="https://example.com/terms/",  # Условия использования API

    # Если API работает за прокси, параметр root_path позволяет указать префикс пути, например, "/api/v1". Э
    # то влияет на документацию и клиентские запросы
    #root_path="/api/v1",
    # включать ли root_path в список серверов в документации OpenAPI. По умолчанию он включён (True)
    root_path_in_servers=False
)


# Обработка исключений
@app.exception_handler(HTTPException)
async def custom_exception_handler(request, exc):
    return {"detail": "Custom error"}




# ---------------------------------------------------------------------------
# несколько методов для одного пути

@app.get("/messages")
async def read_messages():
    return {"message": "GET request"}

@app.post("/messages")
async def create_message():
    return {"message": "POST request"}



















if __name__ == "__main__":
    import uvicorn

    uvicorn.run("2_my_app:app", host="127.0.0.1", port=8000, reload=True)