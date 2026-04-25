from task.dtos import TaskSchema, TaskUpdateSchema
from sqlalchemy.orm import Session
from task.models import TaskModel
from fastapi import HTTPException

def create_task(body:TaskSchema, db:Session):
    data = body.model_dump()

    new_task = TaskModel(title = data["title"], description = data["description"], is_completed = data["is_completed"]) 

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {"status": "Task Created Successfully..", "data": new_task}

def get_task(db:Session):
    task = db.query(TaskModel).all()
    return {"data": task, "status": "OK"}

def get_one_task(task_id:int, db: Session):
    single_task = db.query(TaskModel).get(task_id)
    if not single_task:
        raise HTTPException("Task Not Found")
    return {"task": single_task, "status": "OK"}

def update_task(body: TaskUpdateSchema, task_id: int, db: Session):
    single_task = db.get(TaskModel, task_id)
    
    if not single_task:
        raise HTTPException(status_code=404, detail="Task Not Found")

    update_data = body.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(single_task, field, value)

    db.commit()
    db.refresh(single_task)

    return {"data": single_task, "status": "Updated"}


def delete_task(task_id: int, db: Session):
    single_task = db.get(TaskModel, task_id)
    
    if not single_task:
        raise HTTPException(status_code=404, detail="Task Not Found")
    
    db.delete(single_task)
    db.commit()

    return {"status": "Task Deleted Successfully"}