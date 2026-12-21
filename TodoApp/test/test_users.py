from .utils import *
from ..routers.users import get_db,get_current_user

from fastapi import status

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response = client.get("/user")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() ['username'] == "test_user"
    assert response.json() ['email'] == "test_user@example.com"
    assert response.json() ['first_name'] == "test"
    assert response.json() ['last_name'] == "user"
    assert response.json() ['role'] == "admin"

def test_change_password_success(test_user):
    response = client.put("/user/change_password",json={"current_password":"test_user","new_password":"testuser"})
    assert response.status_code == status.HTTP_204_NO_CONTENT
    db= TestingSessionLocal()
    user=db.query(Users).filter(Users.id==1).first()
    db.close()
    assert bcrypt_context.verify("testuser",user.hashed_password)

def test_change_password_invalid_current_password(test_user):
    response = client.put("/user/change_password",json={"current_password":"wrong_password","new_password":"testuser"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail": "Incorrect Current Password"}

# def test_change_phone_number(test_user):
#     response = client.put("/user/change_phone_number",json={"new_phone_number":"8919382099"})
#     assert response.status_code == status.HTTP_204_NO_CONTENT
