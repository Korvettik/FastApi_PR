from typing import Any, Coroutine

from fastapi import FastAPI, status, HTTPException, Body, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()


# Модель для входных данных (запросов: создание и обновление)
class MessageCreate(BaseModel):
    content: str

# Модель для ответов и хранения в базе данных
class Message(BaseModel):
    id: int
    content: str



# Инициализируем messages_db_web как список объектов Message
messages_db: list[Message] = [Message(id=0, content="Первое сообщение в FastAPI")]




# --------- API эндпоинты для сохранения JSON функциональности------------

@app.get("/messages",
         response_model=list[Message])
async def read_messages() -> list[Message]:
    return messages_db

@app.get("/messages/{message_id}",
         response_model=Message)
async def read_message(message_id: int) -> Message | None:
    for message in messages_db:
        if message.id == message_id:
            return message
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Сообщение не найдено")

@app.post("/messages_b",
          response_model=Message,
          status_code=status.HTTP_201_CREATED)
async def create_message(message: str = Body(...)) -> str:  # СООБЩЕНИЕ ОТПРАВЛЯЕМ В ТЕЛЕ ЗАПРОСА. Символ ...означает, что поле обязательно
    max_id = max((message.id for message in messages_db), default=-1) + 1
    new_message = Message(id=max_id, content=message)
    messages_db.append(new_message)
    return new_message

@app.put("/messages/{message_id}",
         response_model=Message,
         status_code=status.HTTP_200_OK)
async def update_message(message_id: int, message_create: MessageCreate) -> Message:
    for i, message in enumerate(messages_db):
        if message.id == message_id:
            updated_message = Message(id=message_id, content=message_create.content)
            messages_db[i] = updated_message
            return updated_message
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Сообщение не найдено")

@app.delete("/messages/{message_id}",
            status_code=status.HTTP_200_OK)
async def delete_message(message_id: int) -> str:
    for item in enumerate(messages_db):
        if item[1].id == message_id:
            index = item[0]
            messages_db.pop(index)
            return f"Message ID={message_id} deleted!"
    raise HTTPException(status_code=404, detail=f"Not found {message_id}, can't delete.")


@app.delete("/messages",
            status_code=status.HTTP_200_OK)
async def delete_messages() -> str:
    messages_db.clear()
    return "All messages deleted!"











# --------- web API эндпоинты  для рендеринга шаблонов и обработки формы ------------

# Настройка Jinja2 и статических файлов (ДЛЯ ВИЗУАЛИЗАЦИИ СТРАНИЦ)
templates = Jinja2Templates(directory="templates")  # говорим, где искать шаблоны
app.mount("/static", StaticFiles(directory="static"), name="static")  # подключаем папку для обслуживания статический файлов


# GET /web/messages для отображения списка сообщений
@app.get("/web/messages",
         response_class=HTMLResponse  # указывает FastAPI, что ответ должен быть HTML, а не JSON (но это скорее аннотация)
         )
def get_messages_page(request: Request):
    return templates.TemplateResponse(request=request,  # т.е. в шаблон передаем весь объект-запрос (ТАК НУЖНО для Jinja)
                                      name="index.html",  # ссылка на конкретную вьюху
                                      context={'messages': messages_db}  # данные для этой вьюхи (который мы сами форимруем)
                                      )

# GET /web/messages/create для рендеринга формы
@app.get("/web/messages/create",
        response_class=HTMLResponse  # гарантирует, что браузер получит HTML-страницу
         )
def get_create_message_page(request: Request):
    return templates.TemplateResponse(request=request,
                                      name="create.html",
                                      )


# POST /web/messages для обработки создания сообщения
@app.post("/web/messages",
        response_class=HTMLResponse
          )
def post_messages(request: Request,
                  # content  # вот так FastApi считает это параметром Запроса (Query), поэтому тут так нельзя
                  content: str = Form(...)  # извлекая поле content с помощью Form(...) --- а вот така нужно, это данные из формы ВЬЮХИ
                  # FastAPI видит аргумент content . Он идет в тело запроса, находит там поле формы
                  # с именем content и передает его значение в эту переменную.

                  # В отличие от API, где используется MessageCreate для валидации,
                  # здесь мы используем Form для простоты, так как HTML-форма отправляет
                  # данные в формате multipart/form-data, а не JSON --- В ТЕЛЕ ЗАПРОСА от ФОРМЫ на СЕРВЕР
                  ):
    max_id = max((message.id for message in messages_db), default=-1) + 1
    new_message = Message(id=max_id, content=content)
    messages_db.append(new_message)
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"messages": messages_db},
    )



# GET /web/messages/{message_id} для страницы деталей
@app.get("/web/messages/{message_id}",
         response_class=HTMLResponse
         )
def get_messages_message_id(request: Request, message_id: int):
    for message in messages_db:
        if message.id == message_id:
            current_message = message
            return templates.TemplateResponse(request=request,
                                              name="detail.html",
                                              context={'message': current_message}
                                              )
    raise HTTPException(status_code=404, detail=f"Message not found {message_id}")













if __name__ == "__main__":
    import uvicorn

    uvicorn.run("crud:app", host="127.0.0.1", port=8000, reload=True)