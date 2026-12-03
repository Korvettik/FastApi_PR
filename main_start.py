from fastapi import FastAPI
import asyncio
import time


app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello, World!"}

@app.get("/async")
async def async_endpoint():
    print('юзер запрос')
    t0 = time.time()
    print(f"[{t0:.2f}] start")
    await asyncio.sleep(10)  # Имитация асинхронной операции
    return {"message": "This is an async endpoint"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main_start:app", host="127.0.0.1", port=8000, reload=True)