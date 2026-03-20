from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from database import init_db, create_task as db_create_task, get_all_tasks, delete_task as db_delete_task, update_task as db_update_task

app = FastAPI()
init_db()

tasks = get_all_tasks()

class TaskCreator(BaseModel):
    title: str
    done: bool = False

class TaskUpdate(BaseModel):
    title: Optional[str]= None
    done: Optional[bool] = None

#POST
@app.post("/tasks")
def create_task(task: TaskCreator):
    return db_create_task(task.title, task.done)

#GET
@app.get("/tasks")
def get_task(done: Optional[bool] = None):
    output = []
    if done == None:
        return get_all_tasks()
    if done == True:
        for tarefa in tasks:
            if tarefa["done"] == True:
                output.append(tarefa)
        return output
    if done == False:
        for tarefa in tasks:
            if tarefa["done"] == False:
                output.append(tarefa)
        return output
            


#DELETE
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if db_delete_task(task_id):
        return {"Message": "Tarefa deletada"}
    else:
        return {"Message": "Tarefa não encontrada"}

#PUT
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    output =  db_update_task(task_id, task.title, task.done)
    if output is None:
        return {"Message": "Tarefa não encontrada"}
    return output
