from fastapi import FastAPI, HTTPException

# Tipagem do código
from pydantic import BaseModel

app = FastAPI()

# Tipagem do objeto "Task": define os atributos esperados do objeto "Task" e seus tipos
class Task(BaseModel):
    name_task: str
    description_task: str
    # Caso não seja adicionado um "status_task", será adicionado um com o valor padrão "False"
    status_task: bool = False


# Tipagem da lista indicando que armazenará objetos "Task": quando for feito um "for", por exemplo, graças ao "list[Task]", a IDE saberá de que os atributos esperados de cada item da lista serão os descritos em "class Task(BaseModel)"
tasks: list[Task] = []


# Criação da rota para adicionar tarefas
@app.post("/tasks")
# Recebe "Task" como parâmetro
def post_task(task: Task):

    for item in tasks:
        if item.name_task == task.name_task:
            raise HTTPException(
                status_code=400, detail="Você já adicionou essa tarefa!"
            )
    # Adiciona o objeto "tarefa" à lista "tasks"
    tasks.append(task)
    return {"message": "A tarefa foi adicionada com sucesso!"}


# Criação da rota para listar tarefas
@app.get("/tasks")
def get_tasks():
    if not tasks:
        return {"message": "Não existe nenhuma tarefa cadastrada"}
    else:
        return {"tasks": tasks}


# Criação da rota para atualizar tarefa
@app.put("/tasks/{name_task}")
def put_task(name_task: str):
    for task in tasks:
        # Localiza a tarefa pelo campo "name_task"
        if task.name_task == name_task:
            if task.status_task:
                return {"message": "Esta tarefa já foi concluída"}
            else:
                task.status_task = True
                return {"message": "Tarefa atualizada com sucesso"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")


# Criação da rota para deletar tarefa
@app.delete("/tasks/{name_task}")
def delete_task(name_task: str):
    for task in tasks:
        # Localiza a tarefa pelo campo "name_task"
        if task.name_task == name_task:
            tasks.remove(task)
            return {"message": "Sua tarefa foi deletada com sucesso!"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")
