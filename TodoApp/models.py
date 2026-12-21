from sqlalchemy.orm import Mapped
from sqlalchemy.testing.schema import mapped_column

from .database import Base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey



class Users(Base):
    __tablename__ = "users"

    id :Mapped[int] = mapped_column( primary_key=True)
    email:Mapped[str]=mapped_column(unique=True,index=True)
    username:Mapped[str]=mapped_column( unique=True,index=True)
    first_name:Mapped[str]=mapped_column()
    last_name:Mapped[str]=mapped_column()
    hashed_password:Mapped[str]=mapped_column()
    role:Mapped[str]=mapped_column()
    is_active :Mapped[bool]=mapped_column(default=True)
    phone_number:Mapped[str]=mapped_column(server_default="9999999999")





class Todos(Base):
    __tablename__ = "todos"

    id:Mapped[int] = mapped_column( primary_key=True,index=True,autoincrement=True,nullable=False,unique=True) #by default index,autoincrement,unique are true and nullable is false for a primary key (if there is only 1 primary key)
    title:Mapped[str]
    description:Mapped[str]
    priority:Mapped[int]
    completed:Mapped[bool]=mapped_column(default=False)
    owner_id:Mapped[int] = mapped_column(ForeignKey("users.id"))

