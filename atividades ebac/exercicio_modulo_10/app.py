from fastapi import FastAPI, HTTPException

# Tipagem do código
from pydantic import BaseModel

app = FastAPI()

# Tipagem do objeto "Task": define os atributos esperados do objeto "Task" e seus tipos
class Tarefa(BaseModel):
    nome: str
    descricao: str
    # Caso não seja adicionado um "status_task", será adicionado um com o valor padrão "False"
    concluida: bool = False


# Tipagem da lista indicando que armazenará objetos "Task": quando for feito um "for", por exemplo, graças ao "list[Task]", a IDE saberá de que os atributos esperados de cada item da lista serão os descritos em "class Task(BaseModel)"
tasks: list[Tarefa] = []


# Criação da rota para adicionar tarefas
@app.post("/tasks")
# Recebe "Task" como parâmetro
def post_task(task: Tarefa):

    for item in tasks:
        if item.nome == task.nome:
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
@app.put("/tasks/{nome}")
def put_task(nome: str):
    for task in tasks:
        # Localiza a tarefa pelo campo "name_task"
        if task.nome == nome:
            if task.concluida:
                return {"message": "Esta tarefa já foi concluída"}
            else:
                task.concluida = True
                return {"message": "Tarefa atualizada com sucesso"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")


# Criação da rota para deletar tarefa
@app.delete("/tasks/{nome}")
def delete_task(nome: str):
    for task in tasks:
        # Localiza a tarefa pelo campo "name_task"
        if task.nome == nome:
            tasks.remove(task)
            return {"message": "Sua tarefa foi deletada com sucesso!"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")
