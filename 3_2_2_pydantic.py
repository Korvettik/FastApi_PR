# добавим две отдельные модели Pydantic:

# одну для обработки входящих данных (запросов от клиента)
# и вторую для формирования исходящих данных (ответов сервера).
#
# Это позволит разделить логику входа и выхода,


# MessageCreate: Для входных данных в POST и PUT, содержащую только content: str.
# Это позволит клиенту отправлять только текст сообщения, без необходимости указывать id.

# Message: Для ответов и хранения в базе данных, содержащую id: int и content: str.
# Сервер будет генерировать idпри создании и включать его в ответы.


from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# Модель для входных данных (запросов: создание и обновление)
class MessageCreate(BaseModel):
    content: str

# Модель для ответов и хранения в базе данных
class Message(BaseModel):
    id: int
    content: str

# Инициализируем messages_db как список объектов Message
messages_db: list[Message] = [Message(id=0, content="First post in FastAPI")]



# GET /messages: Возвращает весь список сообщений
@app.get("/messages",
         response_model=list[Message]
         )
async def read_messages() -> list[Message]:
    return messages_db




# GET /messages/{message_id}: Получение одного сообщения по ID
@app.get("/messages/{message_id}",
         response_model=Message
         )
async def read_message(message_id: int) -> Message:
    for message in messages_db:
        if message.id == message_id:
            return message
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")



# POST /messages: Создание нового сообщения
@app.post("/messages",
          response_model=Message,
          status_code=status.HTTP_201_CREATED
          )
async def create_message(message_create: MessageCreate) -> Message:
    # Генерируем новый ID на основе максимального существующего
    next_id = max((msg.id for msg in messages_db), default=-1) + 1
    new_message = Message(id=next_id, content=message_create.content)
    messages_db.append(new_message)
    return new_message




# PUT /messages/{message_id}: Обновление существующего сообщения
@app.put("/messages/{message_id}",
         status_code=status.HTTP_200_OK,
         response_model=Message
         )
async def update_message(message_id: int, message_create: MessageCreate) -> Message:
    for i, message in enumerate(messages_db):
        if message.id == message_id:
            updated_message = Message(id=message_id, content=message_create.content)  # создаем новый объект,
            # конструктор Pydantic автоматически валидирует входные данные (id и content) в
            # соответствии с правилами, заданными в модели Message.
            messages_db[i] = updated_message
            return updated_message
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")









# ----------------------------------------------------------------------------------------------
# Path, Query, Body — это действительно декларации ожиданий для входящих данных,
# привязанные к конкретным местам HTTP-запроса (в первую очередь говорят FastAPI откуда взять значение
# (из пути, из query, из тела)):

# Path — параметр из URL-пути (/items/{item_id})
# Query — параметр из query-строки (?skip=0&limit=10)
# Body — тело запроса (JSON и т.п.)
#
# Валидация — это уже следствие того, что вы навешиваете на них типы и Field
# И Field/Annotated задают рамки (min/max, regex, default, описание) для отдельных полей.
# Тут всё верно: это про то, «что клиент имеет право прислать».

class UserCreate(BaseModel):      # ВХОДЯЩИЕ данные
    email: str
    password: str

class UserOut(BaseModel):         # ИСХОДЯЩИЕ данные
    id: int
    email: str
    # пароля здесь нет

@app.post("/users", response_model=UserOut)
def create_user(user: UserCreate) -> UserOut:
    pass

# UserCreate — это BaseModel, и он описывает вход. Более того, Body(...) часто вообще не нужен:
# если параметр — это Pydantic-модель, FastAPI сам понимает, что это тело запроса.
# То есть BaseModel — это более высокоуровневый способ описать вход, чем Body.



# -----------------------------------------------------------------------------------------------





if __name__ == "__main__":
    import uvicorn

    uvicorn.run("3_2_2_pydantic:app", host="127.0.0.1", port=8000, reload=True)