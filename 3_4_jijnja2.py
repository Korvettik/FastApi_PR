from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

# В FastAPI шаблоны рендерятся с помощью TemplateResponse,
# куда передается объект Request и контекст — словарь с данными.
# Например, вы можете передать имя пользователя или список элементов,
# которые Jinja2 вставит в HTML-шаблон. Вот пример интеграции


# request — это объект Request от Starlette/FastAPI, который содержит всю информацию
# о входящем HTTP-запросе:# заголовки (headers), cookies, параметры URL,
# метод запроса (GET, POST и т.д.), тело запроса и другое
# В FastAPI (начиная с версии 0.108.0) request передаётся как именованный аргумент
# request= в TemplateResponse. Это нужно, чтобы Jinja2-шаблоны могли использовать
# объект request внутри себя — например, для доступа к request.url, request.user
# (если есть аутентификация), request.headers

app = FastAPI()
templates = Jinja2Templates(directory="templates")  # хранилище вьюх


@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse(request=request,  # т.е. в шаблон передаем весь объект-запрос
                                      name="index.html",  # ссылка на конкретную вьюху
                                      context={"user_name": "Alice"}  # данные для этой вьюхи (который мы сами форимруем)
                                      )




# Привет, {{ user_name }}!
#  для вывода переменной user_name, переданной в шаблон через контекст,
#  например, {"user_name": "Bob"}. Jinja2 заменит {{ user_name }} на значение "Bob",
#  и пользователь увидит <h1>Привет, Bob!</h1>


# {# Это комментарий, он не отобразится в итоговом HTML #}

# обращение к атрибутам объекта конктекста (оба эквивалентны и работают)
# {"user": {"name": "Alice", "email": "alice@example.com"}}
# Имя: {{ user.name }} --- понятней, но если атрибута нет, вьюха упадет
# Email: {{ user['email'] }}   --- так не упадет если ключа нет или индекса items[0]


# Опциональное поле: {{ optional_field }}
# Если переменная optional_field не передана в контексте,
# Jinja2 выведет пустую строку вместо ошибки


# вывод результатов
# Сумма: {{ 5 + 3 }}
# Степень: {{ 2 ** 3 }}
# Деление: {{ 10 / 2 }}


# логические выражения в условии Если переменные age и verified(например, {"age": 20, "verified": True})
# {% if age >= 18 and verified %}
#     Доступ разрешен.
# {% else %}
#     Доступ запрещен.
# {% endif %}



# Приветствие: {{ "Hello, " ~ name ~ "!" }}   ---- конкатенация строк, если name = "Alice", будет Hello, Alice!
# Элемент в списке: {{ "apple" in fruits }}   ---- вхождение,  если fruits = ["apple", "banana"], то {{ "apple" in fruits }} выведет true



# вызов методов
# Длина списка: {{ items|length }} ---- покажет 2 если items = ["apple", "banana"]
# аналогично может написать и так, если метод есть у объекта {{ items.length() }}





# работа с условиями

# {% if score > 80 %}
#     Отлично!
# {% elif score > 50 %}
#     Хорошо.
# {% else %}
#     Нужно подучить.
# {% endif %}






# работа с циклом For

# <ul>
# {% for item in items %}
#     <li>
#         {{ loop.index }}: {{ item }}     # loop.index, начинается с 1
#         {% if loop.first %}
#             (первый)
#         {% endif %}
#     </li>
# {% endfor %}
# </ul>

# Вывод может быть: <li>1: apple (первый)</li><li>2: banana</li><li>3: cherry</li>







# With для локальных переменных (полезно для временных вычислений в шаблоне)
# Тег with создает локальную переменную total, равную длине списка items

# {% with total = items|length %}
#     Всего элементов: {{ total }}
# {% endwith %}

# Альтернативно можно использовать {% set total = items|length %} без with,
# но with ограничивает область видимости переменной, что делает код чище.







# Цикл с else
# Этот цикл выводит список пользователей (users, например, ["Alice", "Bob"])
# в виде Alice<br>Bob. Если users пустой ([]), выполняется блок else, и выводится
# Нет пользователей.

# {% for user in users %}
#     {{ user }}<br>
# {% else %}
#     Нет пользователей.
# {% endfor %}





# фильтры

# {{ text|upper }}    ---- преобразует строку в верхний регистр, например, "hello" в HELLO
# {{ html_code|striptags }}   ------ удаляет HTML-теги, превращая <p>text</p> в text
# {{ name|title }}  ------ делает первую букву каждого слова заглавной, например, "john doe" в John Doe
# {{ text|upper|trim }} -----  чтобы удалить пробелы и перевести в верхний регистр.






# фильтры для списков

# {{ items|join(', ') }}  ----  бъединяет элементы списка в строку с указанным разделителем, например, ["apple", "banana"] в apple, banana
# {{ numbers|sum }}  -----  вычисляет сумму числового списка, например, [1, 2, 3] в 6
# {{ list|first }}  -----  возвращает первый элемент, например, "apple" из ["apple", "banana"]




# форматирование

# Размер файла: {{ size|filesizeformat }}    ----- преобразует размер в байтах в читаемый формат, например, 1048576 в 1.0 MB.





# Проверка существования

# {% if var is defined %}    ---- проверяет, существует ли переменная var в контексте
# Переменная: {{ var }}
# {% endif %}




# числовые тесты

# {% if number is even %}    ---- even и odd проверяют, является ли число четным или нечетным
# Четное.
# {% elif number is odd %}
# Нечетное.
# {% endif %}



# типы данных
# Jinja2 поддерживает тесты для других типов (number, list, dict)

# {% if value is string %}
# Строка: {{ value }}
# {% endif %}




if __name__ == "__main__":
    import uvicorn

    uvicorn.run("3_4_jinja:app", host="127.0.0.1", port=8000, reload=True)