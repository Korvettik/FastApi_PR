from fastapi import FastAPI, status, HTTPException, Body

app = FastAPI()

messages_db = {0: "First post in FastAPI"}

@app.get("/messages")
async def read_messages() -> dict:
    return messages_db

@app.get("/messages/{message_id}")
async def read_message(message_id: int) -> str:
    try:
        return messages_db[message_id]
    except Exception as e:
        text = e
        # status.HTTP_200_OK  # 200
        # status.HTTP_201_CREATED  # 201
        # status.HTTP_400_BAD_REQUEST  # 400
        # status.HTTP_401_UNAUTHORIZED  # 401
        # status.HTTP_403_FORBIDDEN  # 403
        # status.HTTP_404_NOT_FOUND  # 404
        # status.HTTP_422_UNPROCESSABLE_CONTENT  # 422
        # status.HTTP_500_INTERNAL_SERVER_ERROR  # 500

        # при ошибке доступа к словарю будет не 500 ошибка, а 404 (что логичнее)
        # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")
        # тоже так можно
        raise HTTPException(status_code=404, detail=f"Not found {text}")







@app.post("/messages", status_code=status.HTTP_201_CREATED)
async def create_message(message: str) -> str:  # СООБЩЕНИЕ ОТПРАВЛЯЕМ КАК ПАРАМЕТР ЗАПРОСА (В СТРОКЕ, ЕГО ВИДНО)
    current_index = max(messages_db) + 1 if messages_db else 0
    messages_db[current_index] = message
    return "Message created!"

@app.post("/messages_b", status_code=status.HTTP_201_CREATED)
async def create_message(message: str = Body(...)) -> str:  # СООБЩЕНИЕ ОТПРАВЛЯЕМ В ТЕЛЕ ЗАПРОСА. Символ ...означает, что поле обязательно
    current_index = max(messages_db) + 1 if messages_db else 0
    messages_db[current_index] = message
    return "Message created!"










@app.put("/messages/{message_id}", status_code=status.HTTP_200_OK)
async def update_message(message_id: int, message: str = Body(...)) -> str:
    if message_id not in messages_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")
    messages_db[message_id] = message
    return "Message updated!"










@app.delete("/messages/{message_id}", status_code=status.HTTP_200_OK)
async def delete_message(message_id: int) -> str:
    if message_id not in messages_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message not found")
    messages_db.pop(message_id)
    return f"Message ID={message_id} deleted!"

@app.delete("/messages", status_code=status.HTTP_200_OK)
async def delete_messages() -> str:
    messages_db.clear()
    return "All messages deleted!"




# --------------------------------------------------------------------------------
# тесты
# notes_db = {0: "Study FastAPI", 1: "I like FastAPI"}
# @app.get("/notes")
# async def read_messages() -> dict:
#     return notes_db
#
# tasks_db = {0: "Study FastAPI", 1: "I like FastAPI"}
# @app.get("/tasks/{task_id}")
# async def read_messages(task_id: int) -> str:
#     try:
#         return tasks_db[task_id]
#     except Exception as e:
#         raise HTTPException(status_code=404, detail=f"Task not found")
#
#
#
# reminders_db = {}
#
# @app.post("/reminders", status_code=status.HTTP_201_CREATED)
# async def create_message(message: str = Body(...)) -> str:  # СООБЩЕНИЕ ОТПРАВЛЯЕМ В ТЕЛЕ ЗАПРОСА. Символ ...означает, что поле обязательно
#     current_index = max(reminders_db) + 1 if reminders_db else 0
#     reminders_db[current_index] = message
#     return "Reminder created!"
#
#
# quotes_db = {0: "FastAPI lets you build APIs fast with type hints",
#               1: "Auto docs at /docs and /redoc with OpenAPI",
#               2: "Pydantic validates your data",
#               3: "Depends gives clean Dependency Injection",
#               4: "Use async def and await for concurrency"}
#
# @app.put("/quotes/{quote_id}", status_code=status.HTTP_200_OK)
# async def update_message(quote_id: int, message: str = Body(...)) -> str:
#     if quote_id not in quotes_db:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quote not found")
#     quotes_db[quote_id] = message
#     return "Quote updated!"
#
#
#
# goals_db = {0: "Learn FastAPI basics",
#             1: "Build CRUD app",
#             2: "Write tests with TestClient",
#             3: "Add authentication",
#             4: "Deploy to production"}
#
# @app.delete("/goals/{goal_id}", status_code=status.HTTP_200_OK)
# async def delete_message(goal_id: int) -> str:
#     if goal_id not in goals_db:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Goal not found")
#     goals_db.pop(goal_id)
#     return f"Goal deleted!"
#
#
#
#
#
# comments_db = {0: "First comment in FastAPI"}
#
# @app.get("/comments")
# async def read_comments() -> dict:
#     return comments_db
#
# @app.get("/comments/{comment_id}")
# async def read_comments(comment_id: int) -> str:
#     try:
#         return comments_db[comment_id]
#     except Exception as e:
#         raise HTTPException(status_code=404, detail=f"Comment not found")
#
# @app.post("/comments", status_code=status.HTTP_201_CREATED)
# async def post_comments(message: str = Body(...)) -> str:  # СООБЩЕНИЕ ОТПРАВЛЯЕМ В ТЕЛЕ ЗАПРОСА. Символ ...означает, что поле обязательно
#     current_index = max(comments_db) + 1 if comments_db else 0
#     comments_db[current_index] = message
#     return "Comment created!"
#
# @app.put("/comments/{comment_id}", status_code=status.HTTP_200_OK)
# async def update_comments(comment_id: int, message: str = Body(...)) -> str:
#     if comment_id not in comments_db:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
#     comments_db[comment_id] = message
#     return "Comment updated!"
#
# @app.delete("/comments/{comment_id}", status_code=status.HTTP_200_OK)
# async def delete_comments(comment_id: int) -> str:
#     if comment_id not in comments_db:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
#     comments_db.pop(comment_id)
#     return f"Comment deleted!"







if __name__ == "__main__":
    import uvicorn

    uvicorn.run("3_1_crud:app", host="127.0.0.1", port=8000, reload=True)