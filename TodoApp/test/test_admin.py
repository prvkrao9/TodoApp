from fastapi import status

from .utils import *
from ..routers.admin import get_db,get_current_user
from ..models import Todos

app.dependency_overrides[get_db] = override_get_db()
app.dependency_overrides[get_current_user] = override_get_current_user

def test_admin_read_all_authenticate(test_todos):
    response =client.get("/admin/todos")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{'id': 1, 'priority': 2, 'owner_id': 1,
                                'completed': False, 'title': 'Learn FastAPI', 'description': 'It is awesome'}]

def test_admin_delete_todo(test_todos):
    response = client.delete("/admin/todos/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    db=TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    db.close()
    assert model is None

def test_admin_delete_todo_not_found(test_todos):
    response=client.delete("/todos/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail":"Todo with id 999 not found"}