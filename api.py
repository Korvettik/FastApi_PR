from fastapi import FastAPI, Path
from typing import Annotated

app = FastAPI(
    #docs_url=None,  # отключить показ документации Swagger UI  /docs    ---- Swagger
    #redoc_url=None,  # отключить показ документации Redoc UI   /redoc    ---- Redoc
    # openapi_url = None  # отключить показ OpenApi сырых данных  /openapi.json
)


@app.get("/")
async def welcome() -> dict:
    return {"message": "Hello World"}


# ----------------------------------------------------------------------------
# Если пути находятся в одном каталоге адресного пути (user), то
# все фиксированные пути должны быть объявлены первыми
# перед URL-адресами динамических конечных точек с параметрами пути.
# Таким образом, функция profile() должна быть объявлена первой перед функцией user()
@app.get("/user/profile")
async def profile() -> dict:
    return {"profile": "View profile user"}

@app.get("/user/{user_name}")
async def user(user_name: str) -> dict:
    return {"user": user_name}




# ----------------------------------------------------------------------------
# ПАРАМЕТР ПУТИ

@app.get("/hello/{user}")  # {} принимаем как ПАРАМЕТР ПУТИ
async def welcome_user(user: str) -> dict:
    return {"user": f'Hello {user}'}


@app.get("/hello_fio/{first_name}/{last_name}")  # принимаем несколько параметров пути
async def welcome_user(first_name: str, last_name: str) -> dict:
    return {"user": f'Hello {first_name} {last_name}'}

@app.get("/order/{order_id}")  # принимаем другой тип - число
async def order(order_id: int) -> dict:
    return {"id": order_id}




# --------------------------------------------------------------------------
# ПАРАМЕТРЫ ЗАПРОСА
# http://127.0.0.1:8000/user?username=Ilya&age=33

@app.get("/user_keys")
async def login(username: str | None = None, # Строковый параметр запроса (например, ?username=Ilya) + параметр не обязательный
                age: int = 30  # Целочисленный параметр запроса (например, ?age=33) + значение по умолчанию, если иное не передается
                ) -> dict:
    return {"user_keys": username, "age": age}


# ---------------------------------------------------------------------------
# КОМБИНАЦИЯ параметров пути и параметров запроса
# http://127.0.0.1:8000/employee/Ilya/company/stepik?department=it

# параметры пути указываются в декораторе. А параметры запроса указываются только в определении функции
# в параметрах пути прописывается то, что там точно ожидается, в функции указываем типы этих параметров для валидации.
# параметры запроса в пути не указываем, зато их точно описываем в функции + типы их. Поэтому они точно ожидаются.

@app.get("/employee/{name}/company/{company}")
async def get_employee(name: str, department: str, company: str) -> dict:
    return {"Employee": name, "Company": company, "Department": department}



# ---------------------------------------------------------------------------
# Path --- специальная встроенная функция-класс валидатор. Основное назначение --- не только проверять,
# но и транслировать критерии проверки в документацию Swagger и тд
# РАБОТАЕТ ТОЛЬКО С ПАРАМЕТРАМИ ПУТИ ( не активируется для параметров запроса)

@app.get("/user_path/{username}/{age}")
async def login(username: str = Path(min_length=3,
                                     max_length=15,
                                     description='Enter your username',
                                     example='Ilya'
),
                age: int = Path(ge=0, le=100, description="Enter your age")) -> dict:
    return {"user": username, "age": age}




# ---------------------------------------------------------------------------
# совместное использование

# В Python параметры без значений по умолчанию (обязательные) должны объявляться
# до параметров с значениями по умолчанию (необязательные).
# ПАРАМЕТР СТРОКИ для FastApi является обязательным, т.к. он указан в пути и ожидается

# !!! почему age идет первым, ведь оба параметра пути в данном случае - обязательные.
# Оказывается они обязательные только с точки зрения FastAPI,
# но с точки зрения Python обязательным будет только age.

# http://127.0.0.1:8000/user_p/Ilya?age=33
@app.get("/user_p/{username}")
async def login(
        age: int,  # ДОЛЖЕН ИДТИ ПЕРВЫМ, т.к. он обязательный ПАРАМЕТР ЗАПРОСА (параметр с Path является ПАРАМЕТРОМ ПУТИ,
        # потенциально со значением по умолчанию - такой прикол)
        username: str = Path(min_length=3,
                             max_length=15,
                             description='Enter your username'),
) -> dict:
    return {"user": username, "age": age}



# ---------------------------------------------------------------------------
# Для большей гибкости рекомендуется использовать Annotated из модуля typing.
# Это позволяет задавать параметры пути без зависимости от порядка и избегать синтаксических ошибок
# Annotated позволяет комбинировать тип (str) и валидацию (Path) без присваивания
# значения по умолчанию, что устраняет проблему порядка.

@app.get("/user_a/{username}")
async def login(
        username: Annotated[
            str, Path(min_length=3, max_length=15, description='Enter your username',
                      examples=['Ilya'])],
        age: int) -> dict:
    return {"user": username, "age": age}















# ---------------------------------------------------------------------------
# тесты
# Раздел 2


# @app.get("/products/{product_id}")
# async def detail_view(product_id: int) -> dict:
#     answer = f'Stock number {product_id}'
#     return {"product": answer}

# @app.get("/users/{name}/{age}")
# async def users(name: str, age: int) -> dict:
#     return {"user_name": name, "user_age": age}


# @app.get("/users/admin")
# async def admin() -> dict:
#     return {"message": "Hello admin"}
#
# @app.get("/users/{name}")
# async def users(name: str) -> dict:
#     return {"user_name": name}

# @app.get("/products")
# async def detail_view(item_id: int) -> dict:
#     answer = f'Stock number {item_id}'
#     return {"product": answer}


# @app.get("/users")
# async def users(name: str, age: int) -> dict:
#     return {"user_name": name, "user_age": age}

# @app.get("/users")
# async def users(name: str = 'Undefined',
#                 age: int = 18
#                 ) -> dict:
#     return {"user_name": name, "user_age": age}


# country_dict = {
#     'Russia': ['Moscow', 'St. Petersburg', 'Novosibirsk', 'Ekaterinburg', 'Kazan'],
#     'USA': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Philadelphia'],
# }
# @app.get("/country/{country}")
# async def list_cities(country: str,
#                         limit: int
#                         ) -> dict:
#     return {"country": country, "cities": country_dict[country][:limit]}












if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)
