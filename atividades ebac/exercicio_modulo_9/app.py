from fastapi import FastAPI, HTTPException

app=FastAPI()

tasks=[]

# Criação da rota para adicionar tarefas
@app.post("/addTask")
def post_task(name_task: str, description_task: str, status_task: bool=False): 

    for task in tasks:
        if task["name_task"] == name_task:
            raise HTTPException(status_code=400, detail="Você já adicionou essa tarefa!")

    tasks.append({"name_task":name_task, "description_task":description_task, "status_task":status_task})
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
            task["status_task"] = not task["status_task"]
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