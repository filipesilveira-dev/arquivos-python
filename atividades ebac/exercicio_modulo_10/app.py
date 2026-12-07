from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app=FastAPI()

tasks=[]

class Task(BaseModel):
    name_task:str
    description_task: str

# Criação da rota para adicionar tarefas
@app.post("/addTask")
def post_task(task: Task): 

    for item in tasks:
        if item["name_task"] == task.name_task:
            raise HTTPException(status_code=400, detail="Você já adicionou essa tarefa!")

    tasks.append({"name_task":task.name_task, "description_task":task.description_task, "status_task":False})
    return {"message":"A tarefa foi adicionada com sucesso!"}

# Criação da rota para listar tarefas
@app.get("/listTasks")
def get_tasks():
    if not tasks:
        return {"message":"Não existe nenhuma tarefa cadastrada"}
    else:
        return {"tasks": tasks}

# Criação da rota para atualizar tarefa
@app.put("/updateTask/{name_task}")
def put_task(name_task: str):        
    for task in tasks:
        
        if task["name_task"] == name_task:
            if task["status_task"] == True:
                return {"message": "Esta tarefa já foi concluída"}
            else:
                task["status_task"] = True
                return {"message": "Tarefa atualizada com sucesso"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")

# Criação da rota para deletar tarefa
@app.delete("/deleteTask/{name_task}")
def delete_task(name_task:str):
    for task in tasks:
        if task["name_task"] == name_task:
            tasks.remove(task)
            return {"message": "Sua tarefa foi deletada com sucesso!"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")