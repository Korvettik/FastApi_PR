from fastapi import FastAPI, Depends, Query, HTTPException
from pydantic import BaseModel
from starlette import status
from starlette.requests import Request

app = FastAPI()














async def get_message() -> str:
    return 'Hello from dependency!'

@app.get("/welcome")
async def wellcome(message: str = Depends(get_message)):
    return {"message": message}











async def get_limit(limit:int =10) -> dict:  # limit будет искаться в параметрах запроса Query
    return {"limit": limit}


@app.get("/items")
async def get_items(result: dict = Depends(get_limit)):
    return result
















async def check_auth(token: str = None):  # token будет искаться в параметрах запроса Query
    if token == "secret":
        return True
    else:
        raise HTTPException(401)


@app.get("/profile")
async def get_profile(result: dict = Depends(check_auth)) -> str:
    if result:
        return "User is authorized"








if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="test:app",  # Экземпляр app — это точка входа для маршрутов и middleware
                host="127.0.0.1",
                port=8000,
                reload=True
                )