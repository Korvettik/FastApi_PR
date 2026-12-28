from fastapi import FastAPI, Path, Query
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
# РАБОТАЕТ ТОЛЬКО С ПАРАМЕТРАМИ ПУТИ (не активируется для параметров запроса)

@app.get("/user_path/{username}/{age}")
async def login(username: str = Path(min_length=3,
                                     max_length=15,
                                     description='Enter your username',
                                     examples='Ilya'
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

# Его основная идея в том, чтобы отделить сам тип от дополнительной метаинформации для FastAPI/Pydantic. 
# Поэтому его нужно использовать там, где у вас есть Depends, Query, Path, Header, Body, Field и тд. 
# То есть использовать Annotated нужно там, где действительно есть что к типу прикрепить, 
# а не пытаться оборачивать в него всё подряд

@app.get("/user_a/{username}")
async def login(
        username: Annotated[
            str,
            Path(min_length=3,
                      max_length=15,
                      description='Enter your username',
                      examples=['Ilya'])],
        age: int) -> dict:
    return {"user": username, "age": age}





# ---------------------------------------------------------------------------
# Query --- аналогичная валидация, РАБОТАЕТ ТОЛЬКО С ПАРАМЕТРАМИ ЗАПРОСА
# http://127.0.0.1:8000/user_pq/Ilya?first_name=korvettik
@app.get("/user_pq/{username}")
async def login(
        username: Annotated[
            str,
            Path(min_length=3,
                max_length=15,
                description='Enter your username',
                examples=['permin0ff'])],  # ПАРАМЕТР СТРОКИ
        first_name: Annotated[
            str | None,
            Query(max_length=10)] = None  # ПАРАМЕТР ЗАПРОСА + Он не обязательный = None
) -> dict:
    return {"user": username, "Name": first_name}


# ---------------------------------------------------------------------------
# http://127.0.0.1:8000/user_list?people=Tom&people=Sam&people=Bob передаёт три значения
# для параметра people, которые FastAPI интерпретирует как список.
@app.get("/user_list")
async def search(people: Annotated[list[str], Query()]) -> dict:
    return {"user": people}

@app.get("/user_search")
async def search(
    people: Annotated[
        list[str],
        Query(min_length=1,  # Список должен содержать хотя бы один элемент
              max_length=5,
              description="List of user names",
              examples=[["Tom", "Sam"]])
    ]
) -> dict:
    return {"user": people}






# ---------------------------------------------------------------------------
# валидация с помощью регулярных выражений

@app.get("/user_reg/{username}")
async def login(
        username: Annotated[
            str, Path(min_length=3,
                      max_length=15,
                      description='Enter your username',
                      examples=['permin0ff'])],
        first_name: Annotated[
            str | None,
            Query(max_length=10,
                  pattern="^J|s$")] = None  # либо начинаться с J, либо заканчиваться на s
) -> dict:
    return {"user": username, "Name": first_name}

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



# @app.get("/users/{name}")
# async def get_user(
#         name: Annotated[
#             str,
#             Path(min_length=4,
#                 max_length=20,
#                 description='Enter your name',)]
# ) -> dict:
#     return {"user_name": name}


# @app.get("/category/{category_id}/products")
# async def category(
#         page: int,
#         category_id: Annotated[
#             int,
#             Path(gt=0,
#                 description='Category ID',)]
# ) -> dict:
#     return {"category_id": category_id, "page": page}


profiles_dict = {
    'alex': {'name': 'Александр', 'age': 33, 'phone': '+79463456789', 'email': 'alex@my-site.com'},
}

@app.get("/users")
async def retrieve_user_profile(
        username: Annotated[
            str,
            Query(min_length=2,
                max_length=50,
                description='Имя пользователя',)]
) -> dict:
    if username in profiles_dict:
        return profiles_dict[username]
    else:
        return {'message': f"Пользователь {username} не найден."}



if __name__ == "__main__":
    import uvicorn

    uvicorn.run("1_api:app", host="127.0.0.1", port=8000, reload=True)
