from fastapi import FastAPI, Depends

app = FastAPI()


@app.get("/messages")
async def all_messages(limit: int = 10, page: int = 1):
    return {"messages": [{'limit': limit, 'page': page}]}


@app.get("/comments")
async def all_comments(limit: int = 10, page: int = 1):
    return {"comments": [{'limit': limit, 'page': page}]}










if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="main:app",  # Экземпляр app — это точка входа для маршрутов и middleware
                host="127.0.0.1",
                port=8000,
                reload=True
                )