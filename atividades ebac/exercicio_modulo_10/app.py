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
tarefas: list[Tarefa] = []


# Criação da rota para adicionar tarefas
@app.post("/tarefas")
# Recebe "Task" como parâmetro
def post_task(tarefa: Tarefa):

    for item in tarefas:
        if item.nome == tarefa.nome:
            raise HTTPException(
                status_code=400, detail="Você já adicionou essa tarefa!"
            )
    # Adiciona o objeto "tarefa" à lista "tasks"
    tarefas.append(tarefa)
    return {"message": "A tarefa foi adicionada com sucesso!"}


# Criação da rota para listar tarefas
@app.get("/tarefas")
def get_tasks():
    if not tarefas:
        return {"message": "Não existe nenhuma tarefa cadastrada"}
    else:
        return {"tarefas": tarefas}


# Criação da rota para atualizar tarefa
@app.put("/tarefas/{nome}")
def put_task(nome: str):
    for tarefa in tarefas:
        # Localiza a tarefa pelo campo "name_task"
        if tarefa.nome == nome:
            if tarefa.concluida:
                return {"message": "Esta tarefa já foi concluída"}
            else:
                tarefa.concluida = True
                return {"message": "Tarefa atualizada com sucesso"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")


# Criação da rota para deletar tarefa
@app.delete("/tarefas/{nome}")
def delete_task(nome: str):
    for tarefa in tarefas:
        # Localiza a tarefa pelo campo "name_task"
        if tarefa.nome == nome:
            tarefas.remove(tarefa)
            return {"message": "Sua tarefa foi deletada com sucesso!"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")
