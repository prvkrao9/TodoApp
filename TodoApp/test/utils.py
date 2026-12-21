from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from ..database import Base
from ..main import app
from fastapi.testclient import TestClient
import pytest
from ..models import Todos,Users
from ..routers.auth import bcrypt_context


SQLALCHEMY_DATABASE_URL="sqlite:///./testdb.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread":False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


def override_get_current_user():
    return {'user_name':'test_user','id':1,'user_role':'admin'}


client = TestClient(app)

@pytest.fixture()
def test_todos():
    todo=Todos(
        title="Learn FastAPI",
        description="It is awesome",
        priority=2,
        completed=False,
        owner_id=1
    )
    db=TestingSessionLocal()
    db.add(todo)
    db.commit()
    yield db
    db.close()
    with engine.connect() as connection:
        connection.execute(text("DELETE from todos;"))
        connection.commit()

@pytest.fixture()
def test_user():
    user=Users(
        username='test_user',
        role='admin',
        first_name='test',
        last_name='user',
        email='test_user@example.com',
        hashed_password=bcrypt_context.hash('test_user')
    )
    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    yield user
    db.close()
    with engine.connect() as connection:
        connection.execute(text("DELETE from users;"))
        connection.commit()