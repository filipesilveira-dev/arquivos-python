# Inicialização da variável de controle do primeiro loop 
is_running = True
# Inicialização do dicionário que receberá os livros e suas informações
estoque_acervo={}
# Inicialização do array com o histórico de empréstimos
historico_emprestimos=[]
# Função criada para diminuir a repetição de código. Ela é chamada ao final de cada operação e retorna um valor booleano
def perguntar_continuar() -> bool:
    """Pergunta ao usuário se deseja continuar e retorna True ou False."""
    while True:
        print("\nDeseja realizar outra consulta?")
        opcao = input("1 - Sim | 2 - Não\nDigite sua opção: ").strip()

        if opcao == "1":
            return True
        if opcao == "2":
            print("\nObrigado por utilizar o programa!")
            print("Fim do programa.")
            return False

        print("Opção inválida. Por favor, digite 1 ou 2.")

# Funções de manipulação de livros do acervo
def cadastrar():
    # Variáveis que recebem os inputs do usuário 
    nome_item = str(input("\nDigite o nome do livro: ").lower())
    if nome_item in estoque_acervo:
        print(f"\nO produto {nome_item} já existe. Acesse o menu para atualizar")
        return perguntar_continuar()
    else:
        autor_livro=str(input("\nDigite o autor do livro: "))
        quantidade_item=int(input("\nDigite a quantidade do livro: "))

        # Adiciona o produto utilizando o nome como chave e seu valor com um dicionário aninhado
        estoque_acervo[nome_item] = {
            "autor": autor_livro,
            "quantidade": quantidade_item,
        }
        print(f"\nLivro '{nome_item} | {autor_livro} | {quantidade_item} exemplar(es)' adicionado com sucesso!")
        return perguntar_continuar()

def listar():
    if len(estoque_acervo) == 0:
        print("\nNão há livros cadastrados!")
        return perguntar_continuar()
    else:
        # Função "lambda" para ordenar os livros do acervo
        ordenar_acervo=lambda acervo: sorted(acervo.items())
        # Aplica a função no estoque desordenado
        acervo_ordenado=ordenar_acervo(estoque_acervo)
        # Percorre o dicionário ordenado
        for livro,dados in acervo_ordenado:
             # Variável que recebe o valor da chave "autor"
            autor=dados["autor"]
            # Variável que recebe o valor da chave "quantidade"
            quantidade = dados["quantidade"] 
            # Mostra em tela toda a lista de produtos
            print(f"Título do livro: {livro} | Autor: {autor} | Quantidade disponível: {quantidade} exemplar(res)")
        return perguntar_continuar()

def remover():
    if len(estoque_acervo) == 0:
        print("\nNenhum livro ainda foi cadastrado. Retorne ao menu para começar a cadastrar.")
        return perguntar_continuar()
    else:
        nome_item_deletar = str(input("\nDigite o nome do livro para remover: "))
        # Verifica se a chave (nome do produto) existe no dicionário
        if nome_item_deletar not in estoque_acervo:
            print("O livro não existe. Digite um livro existente.")
            return perguntar_continuar()
        else:
            print(f"Tem certeza que deseja excluir '{nome_item_deletar}'?")
            print('\n1 - Sim | 2 - Não')
            opcao=str(input("\nDigite sua opção:"))
            if opcao not in ["1","2"]:
                print("Digite um opção válida")
            elif opcao == '1':
                # Deleta a chave e o seu respectivo valor do dicionário
                del estoque_acervo[nome_item_deletar]
                print(f"Livro '{nome_item_deletar}' removido com sucesso!")
                return perguntar_continuar()
            else:
                print("\nOperação cancelada")
                return perguntar_continuar()

def atualizar_quantidade():
  if len(estoque_acervo) == 0:
    print("\nNenhum livro ainda foi cadastrado. Retorne ao menu para começar a cadastrar.")
    return perguntar_continuar()

  nome_item_atualizar = input("\nDigite o nome do livro que será atualizado: ").lower()

  if nome_item_atualizar not in estoque_acervo:
    print("\nNão existe o livro no estoque! Digite um nome válido")
    return perguntar_continuar()

  # Se chegou aqui, o livro existe no estoque
  quantidade_item_atualizada = int(input("\nDigite a quantidade de livros atualizada: "))
  estoque_acervo[nome_item_atualizar][
      "quantidade"
  ] = quantidade_item_atualizada

  print(f"\nA quantidade de '{nome_item_atualizar}' foi atualizada para"f" '{quantidade_item_atualizada}'")
  return perguntar_continuar()

def registrar_emprestimo():
    # Caso não haja livros no acervo, mensagem de erro será mostrada
    if len(estoque_acervo) == 0:
        print("\nNenhum livro ainda foi cadastrado. Retorne ao menu para começar a cadastrar.")
        return perguntar_continuar()

    while(True):
        titulo_livro=str(input("\nDigite o título do livro: "))

        # Verifica se o livro existe no estoque antes de verificar a quantidade disponível
        if titulo_livro not in estoque_acervo:
            print(f"\nNão foi encontrado nenhum registro de livro com o título '{titulo_livro}'. Retorne ao menu para cadastrar.")
            continue

        quantidade_emprestada=int(input("\nDigite a quantidade emprestada do livro: "))

        for titulo, dado in estoque_acervo.items():
            if titulo == titulo_livro:
                if quantidade_emprestada > dado["quantidade"]:
                    print(f"\nNão há exemplares o suficiente de '{titulo}' disponíveis para empréstimo - Total de exemplar(es) disponível(eis): {dado["quantidade"]}")
                    continue
                else:
                    qtd=dado["quantidade"]
                    qtd_final=qtd-quantidade_emprestada
                    historico_emprestimos.append(f"'Título do livro: {titulo_livro}' | Quantidade emprestada: {qtd_final}")
                    estoque_acervo[titulo] = {
                        "autor":dado["autor"],
                        "quantidade": qtd_final,
                        }
                    print("\nQuantidade de exemplares atualizada!")
                    return perguntar_continuar()

def exibir_historico_emprestimo():
    if len(historico_emprestimos) == 0:
            print("\nNenhum empréstimo foi realizado!")
            return perguntar_continuar()
    else:
        for emprestimo in historico_emprestimos:
            print("Empréstimos:")
            print(f"\n{emprestimo}")
        return perguntar_continuar()
 
# Laço de repetição "while": executará o código no seu escopo ENQUANTO "is_running" for true
while(is_running):

    opcoes=["Adicionar livro", "Listar livros", "Remover livro", "Atualizar quantidade", "Registrar empréstimo", "Exibir histórico de empréstimos", "Sair"]
    # O "enumerate" retorna sempre uma dupla de valores na ordem fixa (contador, elemento). O "start=1" indica a contagem iniciar no "1"
    menu = [f"{i} - {opcao}" for i, opcao in enumerate(opcoes, start=1)]

    print("\n### Bem-vindo ao Sistema de Gestão de Acervo ###\n")
    print("Escolha a operação:\n")
    # Percorre o array com list comprehension e exibe cada elemento
    for opcao in menu:
        print(opcao)

    # Variável que recebe a escolha do usuário 
    opcao = input("\nDigite o número da operação desejada: ")

# Verifica se a opção escolhida está na lista. Caso NÃO esteja, o loop é reiniciado
    if opcao not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("\n### Inválido! Digite uma opção válida ###\n")
        # Faz o loop voltar ao início"
        continue
    elif opcao == '1':
        # O valor booleano de "is_running" é estabelecido ao final da função "perguntar_continuar" a qual é chamada ao final de cada operação (cadastrar, listar, etc)
        is_running=cadastrar()
    elif opcao == '2':
        is_running=listar()
    elif opcao =='3':
        is_running=remover()
    elif opcao == '4':
        is_running=atualizar_quantidade()
    elif opcao == '5':
        is_running=registrar_emprestimo()
    elif opcao == '6':
        is_running=exibir_historico_emprestimo()
    elif opcao == '7':
        print("\nObrigado por utilizar o programa!")
        print("\nFim do programa")
        is_running=False           


