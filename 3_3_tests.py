from datetime import datetime
from decimal import Decimal
from typing import Annotated

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr, SecretStr

app = FastAPI()




# # Модель
# class Task(BaseModel):
#     id: int
#     title: str
#     completed: bool
#
# tasks = [
#     Task(id=1, title="Купить молоко", completed=False),
#     Task(id=2, title="Позвонить другу", completed=True),
#     Task(id=3, title="Сделать домашку", completed=False),
#     Task(id=4, title="Погулять с собакой", completed=True),
#     Task(id=5, title="Записаться на тренировку", completed=False)
# ]
#
#
# # GET /tasks: Возвращает весь список заданий
# @app.get("/tasks",
#          response_model=list[Task]
#          )
# async def get_tasks() -> list[Task]:
#     return tasks




























# users = []
#
# # Модель создания
# class UserCreate(BaseModel):
#     name: str
#     age: int = Field(
#         ge=18
#     )
#
# # Модель информирования
# class User(BaseModel):
#     id: int
#     name: str
#     age: int = Field(
#         ge=18
#     )
#
# # POST /users: Создание нового сообщения
# @app.post("/users",
#           response_model=User,
#           status_code=status.HTTP_201_CREATED
#           )
# async def create_user(message_create: UserCreate) -> User:
#     # Генерируем новый ID на основе максимального существующего
#     next_id = max((msg.id for msg in users), default=-1) + 1
#     new_message = User(id=next_id, name=message_create.name, age=message_create.age)
#     users.append(new_message)
#     return new_message









































# # Модель
# class User(BaseModel):
#     id: int
#     name: str
#     email: str
#
# users = [
#     User(id=1, name="Алексей", email="alexey@example.com"),
#     User(id=2, name="Мария", email="maria@example.com"),
#     User(id=3, name="Иван", email="ivan@example.com"),
#     User(id=4, name="Елена", email="elena@example.com"),
#     User(id=5, name="Дмитрий", email="dmitry@example.com")
# ]
#
#
# # GET /users/{user_id} Возвращает конкретного пользователя
# @app.get("/users/{user_id}",
#          response_model=User
#          )
# async def get_users(user_id: int) -> User:
#     for user in users:
#         if user.id == user_id:
#             return user
#     raise HTTPException(status_code=404, detail=f"User not found")
































# # Модель
# class UserUpdate(BaseModel):
#     name: str
#     age: int = Field(
#         gt=0
#     )
#
# class User(BaseModel):
#     id: int
#     name: str
#     age: int = Field(
#         gt=0
#     )
#
# users = [
#     User(id=1, name="Алексей", age=25),
#     User(id=2, name="Мария", age=30),
#     User(id=3, name="Иван", age=22),
#     User(id=4, name="Елена", age=28),
#     User(id=5, name="Дмитрий", age=35)
# ]
#
#
# # PUT /users/{user_id} Правит конкретного пользователя
# @app.put("/users/{user_id}",
#          response_model=User
#          )
# async def put_users(user_id: int,
#                     message_user: UserUpdate
#                     ) -> User:
#     for user in enumerate(users):  # [(0, 'яблоко'), (1, 'банан'), (2, 'вишня')]
#         if user[1].id == user_id:
#             new_user = User(id=user[1].id,
#                             name=message_user.name,
#                             age=message_user.age)
#             users.pop(user[0])
#             users.append(new_user)
#             return new_user
#     raise HTTPException(status_code=404, detail=f"User not found")






















# Модель
class Note(BaseModel):
    id: int
    text: str

notes = [
    Note(id=1, text="Купить хлеб"),
    Note(id=2, text="Написать отчет"),
    Note(id=3, text="Позвонить маме"),
    Note(id=4, text="Сходить в спортзал"),
    Note(id=5, text="Прочитать книгу")
]

# DELETE /notes/{note_id} удаляет конкретную заметку
@app.delete("/notes/{note_id}",
         response_model=Note
         )
async def delete_notes(note_id: int,
                    ) -> Note:
    for note in enumerate(notes):  # [(0, 'яблоко'), (1, 'банан'), (2, 'вишня')]
        if note[1].id == note_id:
            deleted_note = note[1]
            notes.pop(note[0])
            return deleted_note
    raise HTTPException(status_code=404, detail=f"Note not found")









if __name__ == "__main__":
    import uvicorn

    uvicorn.run("3_3_tests:app", host="127.0.0.1", port=8000, reload=True)