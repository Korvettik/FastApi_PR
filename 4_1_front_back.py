# CORS (Cross-Origin Resource Sharing) — это механизм браузера, который по умолчанию
# запрещает веб-странице делать запросы к другому домену/порту/протоколу.
# CORS-настройки на сервере говорят браузеру: «этому источнику можно обращаться ко мне».

# это защита браузера, а не сервера

# настройка позволяет фронтенду с одного домена (например, http://localhost:3000) отправлять запросы
# к бэкенду на другом домене (например, http://localhost:8000).

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # разрешить принимать запросы отсюда (хотя сам uvicorn сервер запускают на http://localhost:8000)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Сервер в ответе должен вернуть специальные заголовки:
#
# text
# Access-Control-Allow-Origin: http://localhost:3000
# Access-Control-Allow-Methods: GET, POST, PUT, DELETE
# Access-Control-Allow-Headers: Content-Type, Authorization
# Если этих заголовков нет — браузер блокирует ответ, даже если сервер его реально вернул.
#
# CORSMiddleware в FastAPI автоматически добавляет эти заголовки ко всем ответам.






# Часто требуется защитить API (например, чтобы только авторизованные пользователи могли создавать задачи).
# Пример с JWT в FastAPI

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")  # объект для извлечения токена из заголовков по ключу token

@app.get("/api/protected")
async def protected_route(token: str = Depends(oauth2_scheme)):  # вроде как параметр запроса (синтаксически),
    # но по факту идем извлекать данные из заголовка
    try:
        payload = jwt.decode(token, "SECRET_KEY", algorithms=["HS256"])
        return {"user": payload.get("sub")}
    except JWTError:
        raise HTTPException(status_code=401, detail="Недействительный токен")
