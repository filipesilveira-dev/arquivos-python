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
    contact={"name": "Filipe P. Silveira", "email": "filipesilveira.dev@gmail.com"},
)

# Variáveis hardcoded representando as credenciais de acesso (em sistemas reais não fica assim)
MEU_USUARIO = "admin"
MINHA_SENHA = "admin"

security = HTTPBasic()
basic_auth = Depends(security)


# Tipagem do objeto "Livro"
class Livro(BaseModel):
    nome_livro: str
    autor_livro: str
    ano_livro: int


# Estrutura de dicionário utilizada para representar onde os dados serão armazenados. Em situação real, isso é feito pelo Banco de Dados. A tipagem com "dict[int]" indica que é esperado que meus livros seja um dicionário de dicionários, onde cada dicionário possui como chave um número inteiro (aqui sendo o "id_livro") e seu valor é outro dicionário (Livro)
meus_livros: dict[int, dict] = {}

##### AUTENTICAÇÃO #####


# Função criada para autenticar “usuário” e “senha”: o parâmetro “credentials” vai receber o usuário e a senha enviados pelo cliente e está sendo tipado como “HTTPBasicCredentials”, um objeto com dois atributos, .username e .password. O “= basic_auth” é o valor padrão, que na verdade é uma dependência (Depends(security)). Ao ver isso, o FastAPI executa o HTTPBasic(), que lê o cabeçalho Authorization da requisição, decodifica o usuário e a senha e entrega tudo pronto no credentials
def autenticar_meu_usuario(credentials: HTTPBasicCredentials = basic_auth):
    # Compara o usuário enviado (credentials.username) com o usuário esperado (MEU_USUARIO). O resultado é um booleano (True ou False) guardado na variável. Usamos compare_digest em vez de == porque ele leva sempre o mesmo tempo para comparar, independentemente de onde as strings divergem. Isso impede os timing attacks, em que o atacante mede o tempo de resposta para descobrir a senha letra por letra.
    is_username_correct = secrets.compare_digest(credentials.username, MEU_USUARIO)
    is_password_correct = secrets.compare_digest(credentials.password, MINHA_SENHA)
    if not (is_username_correct and is_password_correct):
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Basic"},
        )  # avisa ao cliente qual tipo de autenticação o servidor espera. É isso que faz o navegador abrir a janelinha pedindo usuário e senha.


##### Método GET #####


# Criação da rota para a busca de informações
@app.get("/livros")
# Função associada ao método GET: o argumento chamado na função GET chama a função que autentica o usuário
# Parâmetros da função GET: a função recebe os argumentos "page", "limit" e "credentials", todos tipados respectivamente como "int", "int" e "HTTPBasicCredentials". Cada argumento possui um valor padrão inicial: o "page" é o inteiro 1, iniciando na primeira página, o "limit" é o inteiro 10, indicando que os 10 primeiros elementos serão mostrados e o "credentials" usa a injeção de dependência do FastAPI "Depends()" para rodar a função "autenticar_meu_usuario" antes de entrar no corpo da rota, bloqueando o acesso caso o usuário ou senha estejam errados.
def get_livros(
    page: int = 1,
    limit: int = 10,
    credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario),
):
    # Verifica se o valor de "page" ou "limit" é menor que "1", pois não existe "página 0" ou com o "limite de zero por página". Um erro é levantado caso pelo menos um dos dois casos seja verdade
    if page < 1 or limit < 1:
        raise HTTPException(
            status_code=400, detail="Page ou limit estão com valores inválidos"
        )
    # Caso não exista "meus_livros", retorna a esturutra {chave:valor} tratando o erro
    if not meus_livros:
        return {"message": "Não existe nenhum livro"}

    # O "meus_livros.items()" transofrma o dicionários "meus_livros" em uma sequência de tuplas (chave, valor) - (id_livro, dados_livro). Já o "sorted(...,key=lambda x : x[0])" ordena as tuplas em ordem crescente usando o primeiro elemento da tupla (id_livro) como critério
    livros_ordenados = sorted(meus_livros.items(), key=lambda x: x[0])

    # Definem onde o corte da lista começa e termina
    start = (page - 1) * limit
    end = start + limit

    livros_paginados = [
        {
            "id": id_livro,
            "nome_livro": livro_data["nome_livro"],
            "autor_livro": livro_data["autor_livro"],
            "ano_livro": livro_data["ano_livro"],
        }
        # Percorre apenas a fatia da página atual, separando a chave (id_livro) e o dicionário interno (livro_data).
        for id_livro, livro_data in livros_ordenados[start:end]
    ]

    # Envia ao cliente os metadados da paginação (página atual, limite por página e total geral de livros cadastrados) junto com a lista livros contendo apenas os itens daquela página.
    return {
        "page": page,
        "limit": limit,
        "total": len(meus_livros),
        "livros": livros_paginados,
    }


# Obs: a associação entre o método e a função é feita por meio de um "decorator": por debaixo dos panos o FastAPI entende que que a função logo abaixo da rota é a função que deve ser associada à rota que, neste caso, é a rota do método GET

#### Método POST ####


# Criação da rota para adicionar informações
@app.post("/adiciona")
# Função associada ao método POST. Nela são passados os pâmetros esperados de uma entidade "livro"
def post_livros(
    id_livro: int,
    livro: Livro,
    credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario),
):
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
def put_livros(
    id_livro: int,
    livro: Livro,
    credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario),
):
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
def delete_livros(
    id_livro: int, credentials: HTTPBasicCredentials = Depends(autenticar_meu_usuario)
):
    if id_livro not in meus_livros:
        raise HTTPException(status_code=404, detail="Esse livro não foi encontrado!")
    else:
        del meus_livros[id_livro]

        return {"message": "Seu livro foi deletado com sucesso!"}
