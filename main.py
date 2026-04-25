from fastapi import FastAPI, Request
from utils.db import Base, engine
from task.models import TaskModel
from task.router import tast_routes
from user.router import user_router
from user.models import UserModel


Base.metadata.create_all(engine)

app = FastAPI(title="My App")

app.include_router(tast_routes)
app.include_router(user_router)
