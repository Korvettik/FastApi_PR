

# @app.get(..., response_model=...))  # указывает, какая модель Pydantic будет использоваться для формирования и валидации ответа API

# Давайте создадим модель Message с полями id (целое число) и content (строка).
# А также заменим словарь messages_db на список объектов Message.

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# Определяем модель Pydantic для сообщения
# одну модель Pydantic(Message), которая использовалась как
# для входящих данных(в запросах POST и PUT),
# так и для исходящих(в ответах GET, POST, PUT)
class Message(BaseModel):
    id: int
    content: str


# БЫЛО
# messages_db = {0: "First post in FastAPI"}

# СТАЛО Инициализируем messages_db как список объектов Message
messages_db: list[Message] = [Message(id=0, content="First post in FastAPI")]


# GET /messages: Возвращает весь список сообщений
@app.get("/messages",
         response_model=list[Message]  # чтобы FastAPI использовал Pydantic для сериализации списка объектов Message в JSON.
         )
async def read_messages() -> list[Message]:
    return messages_db




# GET /messages/{message_id}: Получение одного сообщения по ID
@app.get("/messages/{message_id}",
         response_model=Message  # декларация того, что API вернет наружу (авто json)
         )
async def read_message(message_id: int) -> Message:  # -> Message аннотация типа для IDE
    for message in messages_db:
        if message.id == message_id:
            return message
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")





# POST /messages: Создание нового сообщения
@app.post("/messages",
          response_model=Message,
          status_code=status.HTTP_201_CREATED
          )
async def create_message(message: Message) -> Message:  # принимает объект как Body (если параметр функции имеет тип Pydantic-модели,
    # FastAPI автоматически получает его как тело запроса, поэтому явно указывать Body() не требуется.)
    # Проверяем, что предоставленный ID уникален
    if any(msg.id == message.id for msg in messages_db):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The message ID already exists")
    messages_db.append(message)
    return message





# PUT /messages/{message_id}: Обновление существующего сообщения
@app.put("/messages/{message_id}",
         status_code=status.HTTP_200_OK,
         response_model=Message
         )
async def update_message(message_id: int, updated_message: Message) -> Message:
    # Проверяем, что ID в теле запроса совпадает с ID в пути
    if updated_message.id != message_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The ID in the request body must match the ID in the path")
    for i, message in enumerate(messages_db):
        if message.id == message_id:
            messages_db[i] = updated_message
            return updated_message
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")






# DELETE /messages/{message_id}: Удаление одного сообщения
@app.delete("/messages/{message_id}", status_code=status.HTTP_200_OK)
async def delete_message(message_id: int) -> dict:
    for i, message in enumerate(messages_db):
        if message.id == message_id:
            messages_db.pop(i)
            return {"detail": f"Message ID={message_id} deleted!"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")






# DELETE /messages: Удаление всех сообщений
@app.delete("/messages", status_code=status.HTTP_200_OK)
async def delete_messages() -> dict:
    messages_db.clear()
    return {"detail": "All messages deleted!"}





if __name__ == "__main__":
    import uvicorn

    uvicorn.run("3_2_1_pydantic:app", host="127.0.0.1", port=8000, reload=True)