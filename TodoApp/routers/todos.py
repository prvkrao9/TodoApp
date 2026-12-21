from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException, status, Path,APIRouter,Request
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from ..models import Todos
from ..database import get_db
from .auth import get_current_user
from starlette.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
import traceback


templates=Jinja2Templates(directory="TodoApp/templates")

router = APIRouter(prefix="/todos",tags=["todos"])

db_dependency= Annotated[Session,Depends(get_db)]
user_dependency= Annotated[dict,Depends(get_current_user)]

class TodoRequest(BaseModel):
    title : str =Field(min_length=3)
    description : str =Field(min_length=3,max_length=100)
    priority : int = Field(ge=1,le=5)
    completed : bool


def redirect_to_login():
    redirect_response=RedirectResponse(url="/auth/login-page",status_code=status.HTTP_302_FOUND)
    redirect_response.delete_cookie(key='access_token')
    return redirect_response


##Pages
@router.get("/todo-page",status_code=status.HTTP_200_OK)
async def render_todo_page(request: Request,db:db_dependency):
    try:
        user=await get_current_user(request.cookies.get('access_token'))
        if user is None:
            return redirect_to_login()
        todos=db.query(Todos).filter(Todos.owner_id==user.get('id')).all()
        return templates.TemplateResponse(request,"todo.html",{"todos":todos,"user":user})

    except Exception:
        traceback.print_exc()
        return redirect_to_login()

@router.get('/add-todo-page')
async def render_add_todo_page(request: Request):
    try:
        user=await get_current_user(request.cookies.get('access_token'))
        if user is None:
            return redirect_to_login()
        return templates.TemplateResponse(request,"add-todo.html",{"user":user})
    except Exception:
        traceback.print_exc()
        return redirect_to_login()

@router.get("/edit-todo-page/{todo_id}",status_code=status.HTTP_200_OK)
async def render_edit_todo_page(request: Request,todo_id: int,db:db_dependency):
    try:
        user=await get_current_user(request.cookies.get('access_token'))
        if user is None:
            return redirect_to_login()
        todo=db.query(Todos).filter(Todos.id == todo_id).first()
        return templates.TemplateResponse(request,"edit-todo.html",{"user":user,"todo":todo})
    except Exception:
        traceback.print_exc()
        return redirect_to_login()




## Endpoints
@router.get("/",status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency,db :db_dependency):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    return db.query(Todos).filter(Todos.owner_id==user.get('id')).all()

@router.get("/todo/{todo_id}",status_code=status.HTTP_200_OK)
async def read_todo(user: user_dependency,db :db_dependency,todo_id : int=Path(ge=1) ):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    todo = db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id==user.get('id')).first()
    if todo:
        return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Todo with id {todo_id} not found")

@router.post("/todo",status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency,db :db_dependency,todo_request:TodoRequest):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    new_todo=Todos(**todo_request.model_dump(),owner_id=user.get('id'))
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@router.put("/todo/{todo_id}",status_code=status.HTTP_200_OK)
async def update_todo(user: user_dependency,db :db_dependency,todo_request:TodoRequest,  todo_id : int=Path(ge=1)):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    todo = db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id==user.get('id')).first()
    if todo:
        todo.title = todo_request.title
        todo.description = todo_request.description
        todo.priority = todo_request.priority
        todo.completed = todo_request.completed
        db.commit()
        db.refresh(todo)
        return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Todo with id {todo_id} not found")

@router.delete("/todo/{todo_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency,db :db_dependency,todo_id : int=Path(ge=1)):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    todo_to_delete=db.query(Todos).filter(Todos.id == todo_id).filter(Todos.owner_id==user.get('id')).first()
    if todo_to_delete:
        db.delete(todo_to_delete)
        db.commit()
        return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Todo with id {todo_id} not found")
