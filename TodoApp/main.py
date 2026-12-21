from fastapi import FastAPI,Request,status
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from .models import Base
from .database import engine
from .routers.auth import router as auth_router
from .routers.todos import router as todo_router
from .routers.admin import router as admin_router
from .routers.users import router as users_router

app = FastAPI()

Base.metadata.create_all(bind=engine)



app.mount("/static", StaticFiles(directory="TodoApp/static"), name="static")

@app.get("/")
def test(request: Request):
    return RedirectResponse(url="/todos/todo-page",status_code=status.HTTP_302_FOUND)

@app.get("/health_check")
def health_check():
    return {"status": "healthy"}


app.include_router(auth_router)
app.include_router(todo_router)
app.include_router(admin_router)
app.include_router(users_router)

