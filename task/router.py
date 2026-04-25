from fastapi import APIRouter, Depends
from task import controller
from task.dtos import TaskSchema, TaskUpdateSchema
from utils.db import get_db
from utils.helpers import is_authenticated

tast_routes = APIRouter(prefix="/tasks")

@tast_routes.post("/create")
def create_task(body:TaskSchema, db = Depends(get_db)):
    return controller.create_task(body, db)

@tast_routes.get("/task")
def get_task(db = Depends(get_db), user = Depends(is_authenticated)):
    return controller.get_task(db)

@tast_routes.get("/task/{task_id}")
def get_one_task(task_id:int, db = Depends(get_db)):
    return controller.get_one_task(task_id, db)

@tast_routes.put("/update/{task_id}")
def update_task(body: TaskUpdateSchema, task_id:int, db = Depends(get_db)):
    return controller.update_task(body, task_id, db)

@tast_routes.delete("/delete/{task_id}")
def delete_task(task_id:int, db = Depends(get_db)):
    return controller.delete_task(task_id, db)
