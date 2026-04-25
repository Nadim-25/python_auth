from fastapi import APIRouter, Depends, status, Request
from user import controller
from user.dtos import UserSchema, UserResponseSchema, LoginSchema
from utils.db import get_db
from sqlalchemy.orm import Session

user_router = APIRouter(prefix="/user")

@user_router.post("/register", response_model= UserResponseSchema, status_code=status.HTTP_201_CREATED)
def register(body:UserSchema, db:Session = Depends(get_db)):
    return controller.register(body, db)

@user_router.post("/login", status_code=status.HTTP_200_OK)
def login(body : LoginSchema, db:Session = Depends(get_db)):
    return controller.login_user(body, db)


@user_router.get("/is-auth", status_code=status.HTTP_200_OK, response_model=UserResponseSchema)
def is_auth(request:Request, db:Session = Depends(get_db)):
    return controller.is_authenticated(request, db)