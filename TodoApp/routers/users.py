from typing import Annotated
from fastapi import Depends, HTTPException, status,APIRouter
from passlib.context import CryptContext
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session



from ..database import get_db
from .auth import get_current_user
from ..models import Users

bcrypt_context= CryptContext(schemes=["bcrypt"],deprecated="auto")

router = APIRouter(prefix="/user",tags=["user"])

db_dependency= Annotated[Session,Depends(get_db)]
user_dependency= Annotated[dict,Depends(get_current_user)]

class UserVerification(BaseModel):
    current_password: str
    new_password: str= Field(min_length=8,max_length=20)

class PhoneNumberUpdateRequest(BaseModel):
    new_phone_number: str=Field(min_length=8,max_length=13)

@router.get("/",status_code=status.HTTP_200_OK)
async def get_user_details(user: user_dependency,db: db_dependency):
    if user is None :
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    return db.query(Users).filter(Users.id==user.get('id')).first()

@router.put("/change_password",status_code=status.HTTP_204_NO_CONTENT)
async def change_user_password(user: user_dependency, db: db_dependency, user_verification:UserVerification):
    if user is None :
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    logged_in_user = db.query(Users).filter(Users.id == user.get('id')).first()
    if not bcrypt_context.verify(user_verification.current_password, logged_in_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect Current Password")
    logged_in_user.hashed_password= bcrypt_context.hash(user_verification.new_password)
    db.commit()
    db.refresh(logged_in_user)

@router.put("/update_phone_number",status_code=status.HTTP_204_NO_CONTENT)
async def update_phone_number(user: user_dependency, db: db_dependency, phone_number_request:PhoneNumberUpdateRequest):
    if user is None :
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not Authenticated")
    logged_in_user = db.query(Users).filter(Users.id == user.get('id')).first()
    logged_in_user.phone_number = phone_number_request.new_phone_number
    db.commit()
    db.refresh(logged_in_user)


