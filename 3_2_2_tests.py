from datetime import datetime
from decimal import Decimal
from typing import Annotated

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr, SecretStr

app = FastAPI()

# # Модель
# class User(BaseModel):
#     username: str = Field(
#         ...,
#         min_length=3,
#         max_length=50,
#         description='Имя пользователя'
#         )
#     email: EmailStr = Field(
#         ...,
#         description='Электронная почта пользователя'
#         )
#     is_active: bool = Field(
#         default=True,
#         description='Статус активности пользователя'
#         )


# # Модель
# class Task(BaseModel):
#     title: str = Field(
#         ...,
#         min_length=1,
#         max_length=100,
#         description='Название задачи'
#         )
#     description: str | None = Field(
#         default=None,
#         max_length=500,
#         description='Описание задачи'
#         )
#     is_completed: bool = Field(
#         default=False,
#         description='Статус завершения задачи'
#         )


# # Модель
# class Order(BaseModel):
#     order_id: int = Field(
#         ...,
#         gt=0,
#         description='Уникальный идентификатор заказа'
#         )
#     user_id: int = Field(
#         ...,
#         gt=0,
#         description='Идентификатор пользователя, сделавшего заказ'
#         )
#     total_amount: Decimal = Field(
#         ...,
#         ge=0,
#         description='Общая сумма заказа'
#         )
#     created_at: datetime = Field(
#         ...,
#         description='Дата и время создания заказа'
#         )


# # Модель
# class Address(BaseModel):
#     user_id: int = Field(
#         ...,
#         gt=0,
#         description='Идентификатор пользователя'
#         )
#     city: str = Field(
#         ...,
#         min_length=2,
#         max_length=100,
#         description='Город'
#         )
#     street: str = Field(
#         ...,
#         min_length=2,
#         max_length=200,
#         description='Улица'
#         )
#     postal_code: int = Field(
#         ...,
#         ge=101000,
#         le=999999,
#         description='Почтовый индекс'
#         )


# # Модель
# class Product(BaseModel):
#     product_slug: str = Field(
#         ...,
#         min_length=3,
#         max_length=120,
#         pattern=r"^[a-zA-Z0-9-_]*$", # Строка 1-500 символов, только буквы, цифры, знаки - _
#         description='Слаг продукта'
#         )
#     name: str = Field(
#         ...,
#         min_length=3,
#         max_length=100,
#         description='Название продукта'
#         )
#     price: Decimal = Field(
#         ...,
#         gt=0,
#         description='Цена продукта'
#         )
#     stock: int = Field(
#         ge=0,
#         default=0,
#         description='Количество продукта на складе'
#         )




# # Модель
# class Post(BaseModel):
#     author_id: int = Field(
#             gt=0,
#             description='Идентификатор автора'
#             )
#     title: str = Field(
#         ...,
#         max_length=100,
#         description='Заголовок записи, не более 100 символов'
#         )
#     description: str | None = Field(
#         default=None,
#         max_length=250,
#         description='Описание записи, не более 250 символов'
#         )
#     content: str = Field(
#         description='Контент записи'
#         )
#     created_at: datetime = Field(
#         default_factory=datetime.now,
#         description='Запись создана'
#         )
#     updated_at: datetime | None = Field(
#         default=None,
#         description='Запись обновлена'
#         )
#     is_published: bool = Field(
#         default=False,
#         description='Запись опубликована'
#         )
#     tags: list[str] = Field(
#         default=list(),
#         description='Теги записи'
#         )


# Модель
class User(BaseModel):
    username: str = Field(
            ...,
            min_length=5,
            max_length=20,
            description='Пользовательское имя, от 5 до 20 символов'
            )

    password: SecretStr = Field(
            ...,
            min_length=8,
            max_length=50,
            description='Пароль, от 8 до 50 символов'
            )
    email: EmailStr = Field(
            ...,
            description='Электронная почта'
            )
    first_name: str | None = Field(
            min_length=2,
            max_length=30,
            default=None,
            description='Имя, от 2 до 30 символов'
            )
    last_name: str | None = Field(
            min_length=2,
            max_length=30,
            default=None,
            description='Фамилия, от 2 до 30 символов'
            )
    is_active: bool = Field(
        default=True,
        description='Учётная запись активна'
        )
    is_staff: bool = Field(
        default=False,
        description='Является служебным пользователем'
        )
    is_superuser: bool = Field(
        default=False,
        description='Является суперпользователем'
        )
    date_joined: datetime = Field(
        default_factory=datetime.now,
        description='Зарегистрирован'
        )
    last_login: datetime | None = Field(
        default=None,
        description='Последнее посещение'
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("3_2_2_tests:app", host="127.0.0.1", port=8000, reload=True)