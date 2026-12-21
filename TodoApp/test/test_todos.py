from ..routers.todos import get_db,get_current_user
from fastapi import status
from ..models import Todos
from .utils import *



app.dependency_overrides[get_db]=override_get_db
app.dependency_overrides[get_current_user]=override_get_current_user




def test_read_all_authenticated(test_todos):
    response = client.get("/todos")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{'id': 1, 'priority': 2, 'owner_id': 1,
                                'completed': False, 'title': 'Learn FastAPI','description':'It is awesome'}]

def test_read_one_authenticated(test_todos):
    response = client.get("/todos/1")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'id': 1, 'priority': 2, 'owner_id': 1,
                                'completed': False, 'title': 'Learn FastAPI','description':'It is awesome'}

def test_read_one_authenticated_not_found(test_todos):
    response = client.get("/todos/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail":"Todo with id 999 not found"}


def test_create_todo(test_todos):
    request_data={
        "title":"New Todo",
        "description":"This is the description",
        "priority":2,
        "completed":False
    }
    response = client.post("/todos",json=request_data)
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json() == {'id': 2, 'priority': 2, 'owner_id': 1,
                               'completed': False, 'title': 'New Todo', 'description': 'This is the description'}
    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 2).first()
    db.close()
    assert model.title == request_data.get('title')
    assert model.description == request_data.get('description')
    assert model.priority == request_data.get('priority')
    assert model.completed == request_data.get('completed')


def test_update_todo(test_todos):
    request_data = {
        "title": "Todo Title Updated",
        "description": "This is the description",
        "priority": 5,
        "completed": False
    }
    response = client.put("/todos/1", json=request_data)
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'id': 1, 'priority': 5, 'owner_id': 1,
                               'completed': False, 'title': 'Todo Title Updated', 'description': 'This is the description'}
    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    db.close()
    assert model.title == request_data.get('title')
    assert model.description == request_data.get('description')
    assert model.priority == request_data.get('priority')
    assert model.completed == request_data.get('completed')

def test_update_todo_not_found(test_todos):
    request_data = {
        "title": "Todo Title Updated",
        "description": "This is the description",
        "priority": 5,
        "completed": False
    }
    response = client.put("/todos/999", json=request_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail":"Todo with id 999 not found"}

def test_delete_todo(test_todos):
    response=client.delete("/todos/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    db=TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    db.close()
    assert model is None


def test_delete_todo_not_found(test_todos):
    response=client.delete("/todos/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail":"Todo with id 999 not found"}