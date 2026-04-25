from sqlalchemy.orm import Session
from user.dtos import UserSchema, LoginSchema
from user.models import UserModel
from fastapi import HTTPException, Request, status
import jwt
from pwdlib import PasswordHash
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from utils.settings import settings
from datetime import datetime, timedelta


ACCESS_TOKEN_EXPIRE_MINUTES = 30

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def register(body:UserSchema, db:Session):
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()

    if is_user:
        raise HTTPException(400, detail = "User Already Exist")
    
    password_hash = get_password_hash(body.password)

    new_user = UserModel(
        name = body.name,
        username = body.username,
        hashed_password = password_hash,
        email = body.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def login_user(body:LoginSchema, db:Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, details = "Wrong CredentialUN")
    
    if not verify_password(body.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, details = "Wrong CredentialPW")
    
    exp_time = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    # exp_time = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    token = jwt.encode({"_id": user.id, "exp": exp_time.timestamp()}, settings.SECRET_KEY, settings.ALGORITHM)
    return {"token": token}

# def is_authenticated(request:Request, db:Session):   
#         token = request.headers.get("authorization")
#         if not token:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, details = "No token") 
#         token = token.split(" ")[-1]
        
#         data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
#         user_id = data.get("_id")

#         exp_time = int(data.get("exp"))

#         current_time = datetime.now().timestamp()
#         if current_time > exp_time:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, details = "Token Expired") 
        
#         user = db.query(UserModel).filter(UserModel.id == user_id).first()
#         if not user:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, details = "User not found")
#         return user
    


def is_authenticated(request: Request, db: Session):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=401, detail="No token")

        token = token.split(" ")[-1]

        data = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        user_id = data.get("_id")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")

        return user

    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")

    except InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")    