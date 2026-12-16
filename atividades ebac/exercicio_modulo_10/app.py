import os
import secrets

# Classe usada para montar o caminho até o ".env.local"
from pathlib import Path

# Função que lê um arquivo de texto com linhas "CHAVE=valor" e coloca esses valores nas variáveis de ambiente do processo
from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException

# Ajudam a configurar as autenticações básicas
from fastapi.security import HTTPBasic, HTTPBasicCredentials

# Tipagem do código
from pydantic import BaseModel

##### Lê usuário e senha e impedade o servidor de subir caso não existam #####

# Carrega o .env.local que está na mesma pasta do app.py: "__file__" é o caminho do arquivo atual, "Path(__file__).parent" é a pasta onde o app.py está, "/.env.local" junta esse caminho com o nome do arquivo (o Path sobrescreve o operador / para montar caminhos) e "load_dotenv(...)" abre esse arquivo e lê cada linha "CHAVE=valor" e registra no ambiente do processo
load_dotenv(Path(__file__).parent / ".env.local")

# Lê as variáveis de ambiente e atribui às respectivas variáveis (caso não exista, o valor é "None")
MEU_USUARIO = os.getenv("MEU_USUARIO")
MINHA_SENHA = os.getenv("MINHA_SENHA")

# Validação: falha na inicialização se alguma variável estiver faltando
if not MEU_USUARIO or not MINHA_SENHA:
    raise RuntimeError("Defina MEU_USUARIO e MINHA_SENHA no arquivo .env.local")

##### ##### #####

app = FastAPI()


# Tipagem do objeto "Task": define os atributos esperados do objeto "Task" e seus tipos
class Tarefa(BaseModel):
    nome: str
    descricao: str
    # Caso não seja adicionado um "status_task", será adicionado um com o valor padrão "False"
    concluida: bool = False


# Configura a injeção de dependência de autenticação básica HTTP: exige que o cliente envie usuário e senha antes de executar a função da rota
basic_auth = Depends(HTTPBasic())

# Tipagem da lista indicando que armazenará objetos "Task": quando for feito um "for", por exemplo, graças ao "list[Task]", a IDE saberá de que os atributos esperados de cada item da lista serão os descritos em "class Task(BaseModel)"
tarefas: list[Tarefa] = []

##### AUTENTICAÇÃO #####


# Função que autentica usuário e senha
def autenticar_usuario(credentials: HTTPBasicCredentials = basic_auth):
    is_username_correct = secrets.compare_digest(credentials.username, MEU_USUARIO)
    is_password_correct = secrets.compare_digest(credentials.password, MINHA_SENHA)

    # Validação das credenciais de autenticação
    if not (is_username_correct and is_password_correct):
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Basic"},
        )


##### ROTAS #####


# Criação da rota para adicionar tarefas
@app.post("/tarefas")
# Recebe "Task" e "credentials" como parâmetro. O "credentials" usa a injeção de dependência do FastAPI "Depends()" para rodar a função "autenticar_meu_usuario" antes de entrar no corpo da rota, bloqueando o acesso caso o usuário ou senha estejam errados. Resumindo: só adiciona tarefa quem é autenticado.
def post_task(
    tarefa: Tarefa, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)
):

    for item in tarefas:
        if item.nome == tarefa.nome:
            raise HTTPException(
                status_code=400, detail="Você já adicionou essa tarefa!"
            )
    # Adiciona o objeto "tarefa" à lista "tarefas"
    tarefas.append(tarefa)
    return {"message": "A tarefa foi adicionada com sucesso!"}


# Criação da rota para listar tarefas
@app.get("/tarefas")
# As credenciais estão sendo validadas dentro de "autenticar_usuario"
def get_tasks(
    page: int = 1,
    size: int = 10,
    order_by: str = "nome",
    credentials: HTTPBasicCredentials = Depends(autenticar_usuario),
):

    # Tupla que especifica os valores esperados para "order_by"
    campos_validos = ("nome", "descricao")

    # Validação do critério de ordenação
    if order_by not in campos_validos:
        raise HTTPException(
            status_code=400,
            detail=f"order_by inválido. Valores aceitos: {', '.join(campos_validos)}",
        )

    # Valida apenas valores maiores que zero para "page" e "size"
    if page < 1 or size < 1:
        raise HTTPException(
            status_code=400, detail="Page ou limit estão com valores inválidos"
        )

    # Caso ainda não haja tarefa cadastrada
    if not tarefas:
        return {"message": "Não existe nenhuma tarefa cadastrada"}

    # Ordenação das tarefas: o "getattr" utiliza o valor de "order_by" obtido na URL, "descricao" por exemplo, e ordena cada tarefa dentro de "tarefas" com base nele. O "getattr(t, "descricao")"" equivale a "t.descricao" no caso
    tarefas_ordenadas = sorted(tarefas, key=lambda t: getattr(t, order_by).lower())

    # Definem onde o corte da lista começa e termina
    start = (page - 1) * size
    end = start + size

    # Lista que receberá as tarefas da página em questão
    tarefas_paginadas = []

    # Percorre apenas a fatia da página atual, salvando na lista "tarefas_paginadas" apenas aquelas tarefas da página em específico. Por exemplo, ao alterar a página, "page=2" por exemplo, a fatia muda, mudando quais tarefas serão adicionadas à lista
    for tarefa in tarefas_ordenadas[start:end]:
        tarefas_paginadas.append(
            {
                "nome": tarefa.nome,
                "descricao": tarefa.descricao,
                "concluida": tarefa.concluida,
            }
        )

    # Valores retornam a página atual, a quantidade de tarefas por página, o total de tarefas adicionadas e as tarefas específicas da página em questão, respeitando também o valor de size e ordenadas
    return {
        "page": page,
        "size": size,
        "total": len(tarefas),
        "tarefas": tarefas_paginadas,
    }


# Criação da rota para atualizar tarefa
@app.put("/tarefas/{nome}")
def put_task(
    nome: str, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)
):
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
def delete_task(
    nome: str, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)
):
    for tarefa in tarefas:
        # Localiza a tarefa pelo campo "name_task"
        if tarefa.nome == nome:
            tarefas.remove(tarefa)
            return {"message": "Sua tarefa foi deletada com sucesso!"}

    raise HTTPException(status_code=404, detail="Essa tarefa não foi encontrada!")


# FEEDBACK

# Como sugestão de melhoria, recomendo padronizar o retorno da listagem quando não houver tarefas cadastradas e utilizar variáveis de ambiente para armazenar as credenciais de autenticação. Essa dica não afeta a sua nota e tem como objetivo realizar melhorias ao seu projeto, seguindo as boas práticas!
