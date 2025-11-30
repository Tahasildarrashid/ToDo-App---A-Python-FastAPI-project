# Instead of entire application just make it for one specific route
from fastapi import APIRouter, Depends, HTTPException
from pydantic import *
from pytest import Session
from todo_app.database import *
from typing import Annotated
from todo_app.models import Users
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt
from datetime import datetime, timedelta, timezone

bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated="auto")

router = APIRouter(
    prefix="/auth",
    tags=["Auth End points"]
)

SECRET_KEY = 'ajbwifiwf1239y4724i2wpihfckwjnpwpo8378mqwe'
ALGORITHM = 'HS256'

class Token(BaseModel):
    access_token: str
    token_type: str

def dbConnection():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

# this is nothing but dependency injection
db_dependency = Annotated[Session, Depends(dbConnection)]

form_data_dependency = Annotated[OAuth2PasswordRequestForm, Depends()]

def authenticate_user(username: str, password: str, db):
    user = db.query(Users).filter(Users.username == username).first()
    if not user:
        return False
    
    if not bcrypt_context.verify(password, user.hashed_password):
        return False
    return user

def create_access_token(username: str, user_id: int, expires_delta: timedelta):

    encode = {'sub': username, 'id': user_id}
    expires = datetime.now(timezone.utc) + expires_delta
    encode.update({'exp': expires})
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

@router.post("/token", response_model=Token)
async def login_to_generate_token(form_data: form_data_dependency, db: db_dependency):
    user = authenticate_user(form_data.username, form_data.password, db)
    if not user:
        return "Failed to Authenticate the user"
    
    token = create_access_token(user.username, user.id, timedelta(minutes=60))
    return {"access_token": token, "token_type": "bearer"}

class UserRequest(BaseModel):
    email : str = Field(min_length=10)
    username : str = Field(max_length=24)
    first_name : str = Field(max_length=24)
    last_name : str = Field(max_length=24)
    hashed_password : str = Field(max_length=24)
    is_active : bool = Field(default=True)
    role : str = Field(min_length=5)

@router.post("", status_code=200)
async def create_user(user_req: UserRequest, db: db_dependency):
    result = Users(
        email=user_req.email,
        username=user_req.username,
        first_name=user_req.first_name,
        last_name=user_req.last_name,
        hashed_password= bcrypt_context.hash(user_req.hashed_password),
        is_active=user_req.is_active,
        role=user_req.role,
    )
    db.add(result)
    db.commit()

    return result

@router.get("/users")
async def fetch_data_from_db(db: db_dependency):
    result = db.query(Users).all()
    return result

@router.get("/users/{user_ID}")
async def get_data_by_ID(db: db_dependency, user_ID: int):
    result = db.query(Users).filter(Users.id == user_ID).first()
    if result is None:
        raise HTTPException(status_code=404, details="ID Not Found")
    else:
        return result
    
@router.put("/users/updateUser")
async def update_user_by_ID(db: db_dependency, user_req: UserRequest, user_id: int):
    result = db.query(Users).filter(Users.id == user_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="User Not Found")
    
    result.email = user_req.email
    result.username = user_req.username
    result.first_name = user_req.first_name
    result.last_name = user_req.last_name
    result.hashed_password = user_req.hashed_password
    result.is_active = user_req.is_active
    result.role = user_req.role

    db.add(result)
    db.commit()

@router.delete("/users/deleteUser")
async def delete_user_by_ID(db: db_dependency, user_id: int):
    result = db.query(Users).filter(Users.id == user_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="User Not Found")
    
    db.query(Users).filter(Users.id == user_id).delete()
    db.commit()


# Instead of entire application just make it for one specific route
# from fastapi import FastAPI

# app = FastAPI()

# app.get("/auth")
# async def get_user():
#     return {"user": "Authenticated"}