# pydantic --- библиотека Python для ВАЛИДАЦИИ данных и управления их структурой с
# использованием аннотаций типов. Она позволяет создавать МОДЕЛИ данных (схемы),
# которые определяют, как должны выглядеть данные, и автоматически проверяют их
# на соответствие заданным правилам.

# ЭТО СХЕМА ДЛЯ API (формат представления клиент-сервер), не для ORM

# Path, Query, Body --- ВАЛИДИРУЕТ ТО, ЧТО НА ВХОДЕ в сервер от клиента
# pydantic --- ВАЛИДИРУЕТ ТО, ЧТО НА ВЫХОДЕ от сервера для клиента (ранее в return просто писали словарь, который fastapi по умолчанию возвращал в виде json клиенту)


from pydantic import BaseModel
from typing import Optional, Annotated


class Message(BaseModel):
    id: int  # определение имен полей модели и их типов через аннотации.
    content: str
    tags: Optional[list[str]] = None  # Необязательное поле, по умолчанию None
    tag_s: list[str] | None = None  # Необязательное поле, по умолчанию None
    priority: int = 0  # Поле с значением по молчанию
    metadata: dict[str, int]  # Словарь с ключами-строками и значениями-числами

# Пример использования
message = Message(id=1, content="Hello, Pydantic!", metadata = {'string': 123})
print(message)  # Вывод: id=1 content='Hello, Pydantic!'   Создает экземпляр модели, автоматически валидируя данные.

# model_dump
print(type(message.model_dump()), message.model_dump())  # Сериализация в словарь: {'id': 1, 'content': 'Hello, Pydantic!'}

# model_dump_json
print(type(message.model_dump_json()), message.model_dump_json())  # Сериализация в JSON строку: {"id": 1, "content": "Hello, Pydantic!"}






#  встроенные типы для сложных случаев,
from pydantic import (
    EmailStr,  # Проверяет, что строка является валидным email
    HttpUrl,  # Проверяет, что строка является валидным URL.
    PositiveInt,  # Проверяет, что целое число положительное.
    SecretStr  # скрытие пароля
)







class Author(BaseModel):
    name: str
    email: EmailStr
    password: SecretStr

class Message_new(BaseModel):
    id: int
    content: str
    author: Author  # Вложенная модель


message_new = Message_new(
    id=1,
    content="Hello",
    author=Author(name="Alice", email="alice@example.com", password='123')  #
)
print(message_new)  # id=1 content='Hello' author=Author(name='Alice', email='alice@example.com', password=SecretStr('**********'))
# Чтобы получить реальное значение пароля:
real_password = message_new.author.password.get_secret_value()
print(real_password)  # super_secret_password









# Field позволяет задавать ограничения для полей, такие как длина строки,
# диапазон чисел, регулярные выражения и т.д. По умолчанию все поля в модели обязательные.

from pydantic import Field

class Message(BaseModel):
    id: int = Field(..., gt=0)  # Явно указываем что это обязательное поле (для явности визуально, так все Field обязательные), число больше 0
    content: str = Field(min_length=1, max_length=500, pattern=r"^[a-zA-Z0-9\s!,.?]*$")  # Строка 1-500 символов, только буквы, цифры, пробелы и знаки
    priority: float = Field(default=0.0, ge=0.0, le=10.0)  # Число от 0 до 10

    # username: str = Field(min_length=3, max_length=50)
    username: Annotated[str, Field(min_length=3, max_length=50)]  # вариация

# Успешная валидация
message = Message(id=1, content="Hello, world!", priority=5.0, username='Ilya')
# Ошибки валидации
# message = Message(id=0, content="", priority=15.0, username='Ilya')  # Ошибка: id <= 0, content пустой, priority > 10









# Для сложных проверок, выходящих за рамки Field, используется декоратор @field_validator.
# Он позволяет писать пользовательские функции для проверки отдельных полей.
from pydantic import field_validator

class Message(BaseModel):
    content: str = Field(min_length=1, max_length=500)

    @field_validator("content")  # Применяет валидатор к полю content
    @classmethod
    def check_forbidden_words(cls, value):
        forbidden_words = ["spam", "offensive"]
        if any(word in value.lower() for word in forbidden_words):
            raise ValueError("Message contains forbidden words")
        return value

message = Message(content="Hello, world!")  # OK
# message = Message(content="This is spam")  # Ошибка: Message contains forbidden words














# Можно валидировать несколько полей одновременно:

# опциональный параметр info содержит дополнительную информацию о процессе валидации.
# Его свойство info.data — это словарь со значениями других полей модели, которые Pydantic
# уже успел успешно провалидировать.
# В этом примере валидируется поле content. К этому моменту поле id, объявленное выше,
# уже проверено, поэтому его значение доступно через: info.data.get("id"). Это позволяет
# сравнивать значение текущего поля со значениями других полей модели. Здесь мы используем
# info.data, чтобы проверить, содержится ли id сообщения в строке content.

class Message(BaseModel):
    id: int
    content: str

    @field_validator("content")
    @classmethod
    def check_content_id_match(cls, value, info):
        if str(info.data.get("id", "")) not in value:
            raise ValueError("Content must contain the ID")
        return value

message = Message(id=1, content="Message 1")  # OK
# message = Message(id=1, content="No ID here")  # Ошибка: Content must contain the ID





















# Pydantic декоратор @model_validator используется для валидации на уровне модели,
# когда нужно проверить взаимосвязь между несколькими полями. Он позволяет выполнять проверки,
# учитывающие значения нескольких полей одновременно, до или после стандартной валидации.

from pydantic import model_validator

class User(BaseModel):
    name: str
    age: int
    email: str

    @model_validator(mode='after')  # mode='after' — валидация после преобразования (чаще используется). mode='before' — валидация до преобразования данных в типы модели.
    def check_age_and_email(self):
        if self.age < 18 and self.email:
            raise ValueError("Несовершеннолетним нельзя указывать email")
        return self  # именно так

# Пример использования
data = {"name": "Alice", "age": 16, "email": "alice@example.com"}
try:
    user = User.model_validate(data)
except ValueError as e:
    print(e)  # Выведет: Несовершеннолетним нельзя указывать email




















# Pydantic активно использует typing.Annotated для создания кастомных типов с ограничениями,
# которые можно задавать с помощью StringConstraints, Field, а также классов из библиотеки
# annotated_types (Gt, Ge, Lt, Le и тд).

from pydantic.types import StringConstraints

Username = Annotated[str, StringConstraints(min_length=3, max_length=20, pattern=r"^[a-zA-Z0-9_]+$")]

class User(BaseModel):
    username: Username

user = User(username="john_doe")  # OK
# user = User(username="ab")  # Ошибка: слишком короткое имя



from annotated_types import Ge, Le

Age = Annotated[int, Ge(18), Le(100)]

class User(BaseModel):
    age: Age










# Для чисел с плавающей точкой можно задавать точность
from decimal import Decimal

class Product(BaseModel):
    price: Decimal = Field(max_digits=6, decimal_places=2)  # Например, 1234.56

product = Product(price=1234.56)  # OK
# product = Product(price=1234567.89)  # Ошибка: слишком много цифр








# Pydantic 2 поддерживает строгий режим валидации через strict=True
class Message(BaseModel):
    id: int = Field(strict=True)

message = Message(id=123)  # OK
# message = Message(id="123")  # Ошибка: String is not allowed in strict mode







# -------------------------------------------------------------------------------------------


