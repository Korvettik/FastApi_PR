from fastapi import FastAPI, Depends, Query, HTTPException
from pydantic import BaseModel
from starlette import status

app = FastAPI()


# limit --- это количество записей на страницу
# page --- это номер страницы. 
# Например, используя пагинацию, первый эндпоинт будет выводить все сообщения 
# из нашей БД, а второй будет выводить все комментарии

# ту логику не будем реализовывать, основная цель, показать
# как мы можем использовать зависимости в наших проектах

@app.get("/messages")
async def all_messages(limit: int = 10, page: int = 1):
    return {"messages": [{'limit': limit, 'page': page}]}


@app.get("/comments")
async def all_comments(limit: int = 10, page: int = 1):
    return {"comments": [{'limit': limit, 'page': page}]}

# у нас есть дублирование кода в плане параметров которые получают наши эндпоинты. 
# зависимости будут решать эту проблему













async def pagination_func(limit: int = 10, page: int = 1):
    return [{'limit': limit, 'page': page}]

# Depends из FastAPI принимает функцию и автоматически вызывает её при обращении к эндпоинту. 
# Значение, которое возвращает эта функция, становится доступным внутри эндпоинта
# в документации этипа параметры определяются как параметры запроса (query),
#  т.е. БУДТО МЫ ПЕРЕДАЛИ /messages?limit=10&page=1
@app.get("/messages")
async def all_messages(pagination: list = Depends(pagination_func)):  # для доступа к маршруту должна быть удовлетворена зависимость pagination_func
    return {"messages": pagination}


@app.get("/comments")
async def all_comments(pagination: list = Depends(pagination_func)):
    return {"comments": pagination}
























async def pagination_func(limit: int = Query(10, ge=0), # добавляем валидацию для параметра limit
                          page: int = 1
                          ):
    return [{'limit': limit, 'page': page}]














# Если зависимость - это объект, 
# у него могут быть атрибуты (переменные), которые хранят какие-то данные. Мы можем получить доступ к этим атрибутам.
# у него могут быть методы (функции), которые выполняют какие-то действия. Мы можем вызывать эти методы.

# Функции, которые используют зависимость, не должны знать, как эта зависимость создается. 
# Они просто знают, что зависимость существует и что они могут ее использовать.

class Post(BaseModel):
    id: int
    text: str


db = []


async def get_post_or_404(id: int):
    try:
        return db[id]  #    по индексу списка вернет объект Post
    except IndexError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


# FastAPI САМ ВЫЗЫВАЕТ указанную функцию перед вызовом вашего эндпоинта и передаёт её результат в аргумент.

"""
Depends(func) говорит FastAPI: «вызови func перед эндпоинтом, разреши все её параметры 
(из path, query, body, других Depends и т.д.) и подставь результат сюда».
"""


"""
1. FastAPI видит Depends(get_post_or_404) в сигнатуре get_message.
2. Анализирует сигнатуру get_post_or_404(id: int) — видит параметр id: int.
3. Ищет откуда взять id — находит {id} в пути /message/{id} и автоматически передаёт его.
4. Вызывает get_post_or_404(id=0):
5. если db[0] есть → возвращает объект Post;
6. если нет → бросает HTTPException(404), и эндпоинт get_message вообще не вызывается — FastAPI сразу возвращает клиенту 404.
7. Если всё ок — результат (Post) попадает в аргумент post.
8. Выполняется тело get_message, возвращается post.
"""


"""
То есть get_post_or_404 - обычная функция, которую FastAPI вызывает как часть обработки запроса.
"""
@app.get("/message/{id}")
async def get_message(post: Post = Depends(get_post_or_404)):  # 3. область видимости выполнения get_post_or_404 совпадает с областью видимости app.get("/message/{id}") и get_message
    return post


@app.post("/message", status_code=status.HTTP_201_CREATED)
async def create_message(post: Post) -> str:
    post.id = len(db)
    db.append(post)
    return "Message created!"


@app.put("/message/{id}")
async def update_message(post: Post = Depends(get_post_or_404)):
    pass


@app.delete("/message/{id}")
async def delete_message(post: Post = Depends(get_post_or_404)):
    pass




















if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="main:app",  # Экземпляр app — это точка входа для маршрутов и middleware
                host="127.0.0.1",
                port=8000,
                reload=True
                )