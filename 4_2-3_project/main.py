from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware   # Позволяет настроить CORS для взаимодействия фронтенда Vue.js с бэкендом (текущим)
from pydantic import BaseModel

# Создаём приложение FastAPI
app = FastAPI(title="Messages CRUD"  # задаёт название API, которое отображается в Swagger UI (по адресу /docs)
              )
# Настраиваем CORS для взаимодействия с фронтендом  (управляет кросс-доменными запросами)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Разрешает запросы с любых доменов (удобно для разработки,
    # но в продакшене указываем конкретные, например, ["http://localhost:5173"]
    # allow_origins=["http://localhost:5173"],
    allow_credentials=True,  # Разрешает отправку куки (не используем в проекте)
    allow_methods=["*"],  # Разрешает все HTTP-методы (GET, POST, PUT, DELETE) для CRUD
    allow_headers=["*"],  # Разрешает любые заголовки
)


# Модель Pydantic для создания нового сообщения (для POST)
class MessageCreate(BaseModel):
    content: str

# Модель Pydantic для частичного обновления сообщения (для PUTCH)
class MessageUpdate(BaseModel):
    content: str | None = None

# Модель Pydantic для представления сообщения в ответах API (для GET)
class Message(BaseModel):
    id: int
    content: str


# Простая "база данных" в памяти для хранения сообщений
messages_db: list[Message] = [Message(id=0, content="First post in FastAPI")]





# Функция для генерации следующего ID
def next_id() -> int:
    return max((m.id for m in messages_db), default=-1) + 1    # Если список пустой, возвращается -1 (значение по умолчанию)


# Эндпоинт для получения списка сообщений
@app.get("/messages",
         response_model=list[Message]
         )
async def list_messages() -> list[Message]:
    return messages_db


# Эндпоинт для создания сообщения
@app.post("/messages",
          response_model=Message,
          status_code=201
          )
# payload: MessageCreate — это Pydantic-модель, 
# и для неё правило однозначное: модель → тело запроса (body), а не query.
async def create_message(payload: MessageCreate) -> Message:
    m = Message(id=next_id(), content=payload.content)
    messages_db.append(m)
    return m



# Вспомогательная функция для получения индекса сообщения по ID
def get_index(message_id: int) -> int:
    for i, m in enumerate(messages_db):
        if m.id == message_id:
            return i
    return -1  # конвенция для "не найдено"




# Эндпоинт для получения одного сообщения
@app.get("/messages/{message_id}",
         response_model=Message
         )
async def get_message(message_id: int) -> Message:
    idx = get_index(message_id)
    if idx < 0:
        raise HTTPException(status_code=404, detail="Message not found")
    return messages_db[idx]


# Эндпоинт для частичного обновления сообщения
@app.patch("/messages/{message_id}",
           response_model=Message
           )
async def update_message(message_id: int,
                         payload: MessageUpdate
                         ) -> Message:
    # Ищем индекс сообщения по ID
    idx = get_index(message_id)

    # Если сообщение не найдено, возвращаем ошибку 404
    if idx < 0:
        raise HTTPException(status_code=404, detail="Message not found")

    # Обновляем только переданные поля
    if payload.content is not None:
        messages_db[idx].content = payload.content

    return messages_db[idx]




# Эндпоинт для полной замены сообщения
@app.put("/messages/{message_id}",
         response_model=Message
         )
async def replace_message(message_id: int,
                          payload: MessageCreate
                          ) -> Message:
    idx = get_index(message_id)
    if idx < 0:
        raise HTTPException(status_code=404, detail="Message not found")
    updated = Message(id=message_id, content=payload.content)
    messages_db[idx] = updated
    return updated


# Эндпоинт для удаления сообщения
@app.delete("/messages/{message_id}",
            status_code=204
            )
async def delete_message(message_id: int):
    # Ищем индекс сообщения по ID
    idx = get_index(message_id)

    # Если сообщение не найдено, возвращаем ошибку 404
    if idx < 0:
        raise HTTPException(status_code=404, detail="Message not found")

    # Удаляем сообщение из базы данных
    messages_db.pop(idx)




if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="main:app",  # Экземпляр app — это точка входа для маршрутов и middleware
                host="127.0.0.1",
                port=8000,
                reload=True
                )