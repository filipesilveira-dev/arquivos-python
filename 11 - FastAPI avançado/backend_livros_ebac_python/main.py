# API de livros

# Métodos do protocolo HTTP padrões da arquitetura API REST
# POST
# GET
# PUT
# DELETE

# O "HTTPException" será utilzado para tratamento de erros
# from typing import Optional

# O módulo os faz a ponte entre o seu código e o sistema operacional. Em APIs, o uso mais comum é ler variáveis de ambiente, ou seja, configurações que não devem ficar "hardcoded" no código.
import os

# O módulo secrets gera números e textos aleatórios criptograficamente seguros. É a escolha certa sempre que a aleatoriedade tem a ver com segurança.
import secrets
from typing import Optional

# Esse import vem do sistema de type hints (anotações de tipo). Ele indica que um valor pode ser de um tipo ou None.
from fastapi import Depends, FastAPI, HTTPException

# Ajudam a configurar as autenticações básicas
from fastapi.security import HTTPBasic, HTTPBasicCredentials

# Utilizado para estruturar informações
from pydantic import BaseModel

# A variável "app" recebe o FastAPI
app = FastAPI(
    title="API de livros",
    description="API para gerenciar catálogo de livros",
    version="1.0.0",
    contact={
        "name": "Filipe P. Silveira",
        "email": "filipesilveira.dev@gmail.com"
    }
)

# Variáveis hardcoded representando as credenciais de acesso (em sistemas reais não fica assim)
MEU_USUARIO="admin"
MINHA_SENHA="admin"

security=HTTPBasic()
basic_auth = Depends(security)

# Estrutura de dicionário utilizada para representar onde os dados serão armazenados. Em situação real, isso é feito pelo Banco de Dados. A tipagem com "dict[int]" indica que é esperado que meus livros seja um dicionário de dicionários, onde cada dicionário possui como chave um número inteiro (aqui sendo o "id_livro") e seu valor é o que está definido em "Livro"
meus_livros: dict[int, Livro] = {}

# Tipagem do objeto "Livro"
class Livro(BaseModel):
    nome_livro: str
    autor_livro: str
    ano_livro: int

##### AUTENTICAÇÃO #####

def autenticar_meu_usuario(credentials: HTTPBasicCredentials = Depends(security)):
    is_username_correct = secrets.compare_digest(credentials.username, MEU_USUARIO)
    is_password_correct = secrets.compare_digest(credentials.username, MINHA_SENHA)
    if not (is_username_correct and is_password_correct):
        raise HTTPException(status_code=401, details="Usuário ou senha incorretos",
        headers={"WWW-Autenticate": "Basic"})

##### Método GET #####

# Criação da rota para a busca de informações
@app.get("/livros")
# Função associada ao método GET: o argumento chamado na função GET chama a função que autentica o usuário
def get_livros(credentials: HTTPBasicCredentials=Depends(autenticar_meu_usuario)):
    # Caso não exista "meus_livros", retorna a esturutra {chave:valor} tratando o erro
    if not meus_livros:
        return {"message": "Não existe nenhum livro"}
    # Caso exista "meus_livros", retorna a estrutura {chave:valor} contendo no valor "meus_livros"
    else:
        return {"livros": meus_livros}


# Obs: a associação entre o método e a função é feita por meio de um "decorator": por debaixo dos panos o FastAPI entende que que a função logo abaixo da rota é a função que deve ser associada à rota que, neste caso, é a rota do método GET

#### Método POST ####


# Criação da rota para adicionar informações
@app.post("/adiciona")
# Função associada ao método POST. Nela são passados os pâmetros esperados de uma entidade "livro"
def post_livros(id_livro: int, livro: Livro,credentials: HTTPBasicCredentials=Depends(autenticar_meu_usuario)):
    # Caso já exista um livro com esse "id", será retornado um erro
    if id_livro in meus_livros:
        # O "status code 400" indica que houve um erro da parte de quem enviou. Nesse caso, o cliente solicitou adicionar um livro que já existe
        raise HTTPException(status_code=400, detail="Esse livro já existe, parça!")
    # Caso não exista, então o livro deve ser adicionado no banco de dados (aqui representado pela estrutura de dicionário "meus_livros"). No caso, seu "id_livro" será utilizado como chave para adicionar os demais dados
    else:
        # Aqui os argumentos passados são utilizados para inserir os dados do livro
        # O "dict()" pega todas as informações presentes em "livro"
        meus_livros[id_livro] = livro.dict()
        return {"message": "O livro foi criado com sucesso!"}


#### Método PUT ####


# Diferentemente dos métodos anteriores, para atualizar um livro específico no banco de dados, é necessário identificar esse livro de maneira única. Dessa forma, seu número de "id" é geralmente utilizado. Perceba que ele está sendo passado na rota por meio de um parâmetro de rota
@app.put("/atualiza/{id_livro}")
# Semelhante ao método POST, também serão passados como argumento os dados sobre o livro que será atualizado
def put_livros(id_livro: int, livro: Livro, credentials: HTTPBasicCredentials=Depends(autenticar_meu_usuario)):
    # meu_livro=meus_livros.get(id_livro) -> meu_livro={"titulo": "Livro antigo", "autor": "Autor antigo"}
    if id_livro not in meus_livros:
        # Caso o livro com "id" passado não seja localizado, uma mensagem de erro será retornada. O status code 404 indica justamente que o servidor de API não encontrou o que foi passado na URL
        raise HTTPException(status_code=404, detail="Esse livro não foi encontrado!")
    # Caso exista o livro em questão, a chave dentro do livro em questão recebe o novo valor passado como argumento. Lembrando que a variável "meu_livro" está recebendo o livro do "id passado como argumento"
    else:
        # Dentro do dicionário será selecionado o dicionário com "id_livro" passado como argumento. Este livro deste "id_livro" passado como argumento receberá (será atualizado) com as infromações do "livro:Livro" passado como argumento (no caso, aquilo que foi passado como JSON no body). O ".dict()" converte o objeto Pydantic "livro" em um dicionário Python comum, permitindo armazená-lo/sobrescrevê-lo em "meus_livros[id_livro]" com os novos valores do corpo da requisição
        meus_livros[id_livro] = livro.dict()
        # Retorna uma mensagem indicando que deu certo atualizar
        return {"message": "As informações do seu livro foram atualizadas com sucesso"}


#### Método DELETE ####


@app.delete("/deletar/{id_livro}")
def delete_livros(id_livro: int, credentials: HTTPBasicCredentials=Depends(autenticar_meu_usuario)):
    if id_livro not in meus_livros:
        raise HTTPException(status_code=404, detail="Esse livro não foi encontrado!")
    else:
        del meus_livros[id_livro]

        return {"message": "Seu livro foi deletado com sucesso!"}
