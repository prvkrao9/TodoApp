
from .utils import *
from ..routers.auth import get_db,authenticate_user,create_access_token,SECRET_KEY,ALGORITHM,get_current_user
from jose import jwt
from datetime import timedelta
import pytest
from fastapi import HTTPException,status
app.dependency_overrides[get_db] = override_get_db


def test_authenticate_user(test_user):
    db=TestingSessionLocal()
    authenticated_user=authenticate_user(test_user.username,"test_user",db)
    assert authenticated_user is not None
    assert authenticated_user.username == "test_user"

    non_existent_user = authenticate_user("wrong_username","non_existent_user",db)
    assert non_existent_user is False

    wrong_password_user = authenticate_user(test_user.username,"wrong_password",db)
    assert wrong_password_user is False

def test_create_access_token():
    token=create_access_token(username="test_user",user_id=1,role="admin",expires_delta=timedelta(minutes=10))
    decoded_token=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM],options={"verify_format":False})
    assert decoded_token["sub"] == "test_user"
    assert decoded_token["id"] == 1
    assert decoded_token["role"] == "admin"

@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    encode = {"sub": "test_user", "id": 1, "role": "admin"}
    token=jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    user=await get_current_user(token=token)
    assert user=={"username":"test_user","id":1,"user_role":"admin"}

@pytest.mark.asyncio
async def test_get_current_user_missing_payload():
    encode = {"role": "admin"}
    token=jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    with pytest.raises(HTTPException) as exception_info:
        await get_current_user(token=token)

    assert exception_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert exception_info.value.detail == "Could not validate credentials"
