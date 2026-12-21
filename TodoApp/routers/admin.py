from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException, status, Path,APIRouter
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from ..models import Todos
from ..database import get_db
from .auth import get_current_user


router = APIRouter(prefix="/admin",tags=["Admin"])

db_dependency= Annotated[Session,Depends(get_db)]
user_dependency= Annotated[dict,Depends(get_current_user)]

@router.get("/todos",status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency,db :db_dependency):
    if user is None :
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    elif user.get("user_role") !="admin":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authorized to perform this action")
    return db.query(Todos).all()

@router.delete("/todos/{todo_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency,db :db_dependency,todo_id : int=Path(ge=1)):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    elif user.get("user_role") !="admin":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authorized to perform this action")
    todo_to_delete=db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_to_delete:
        db.delete(todo_to_delete)
        db.commit()
        return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Todo with id {todo_id} not found")