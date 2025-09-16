estoque = {"nome": ["Capivara"], "preco": [100.00], "quantidade": [10]}

def mostrar_estoque():
    print("\nEstoque Atual:")
    if len(estoque["nome"]) == 0:
        print("Nenhum produto no estoque.\n")
    else:
        for i in range(len(estoque["nome"])):  
            print(f"Produto: {estoque['nome'][i]} / Preço: R${estoque['preco'][i]:.2f} / Quantidade: {estoque['quantidade'][i]}")
    print("")

def menu():
    print("Menu do Estoque\n")
    print("1 - Adicionar um novo produto ao estoque")
    print("2 - Remover um produto do estoque por nome")
    print("3 - Listar todos os produtos no estoque")
    print("4 - Atualizar informações de um produto existente")
    print("5 - Sair do programa")
    escolha = input("Escolha uma opção (1-5): ")
    return escolha

def adicionar_produto():
    nome = str(input("Digite o nome do produto: "))
    preco = float(input("Digite o preço do produto: "))
    quantidade = int(input("Digite a quantidade do produto: "))
    estoque["nome"].append(nome)
    estoque["preco"].append(preco)
    estoque["quantidade"].append(quantidade)
    print(f"\nProduto {nome} adicionado com sucesso!\n")

def remover_produto():
    mostrar_estoque()
    nome = str(input("Digite o nome do produto que deseja remover: "))
    if nome in estoque["nome"]:   
        index = estoque["nome"].index(nome)
        estoque["nome"].pop(index)
        estoque["preco"].pop(index)
        estoque["quantidade"].pop(index)
        print(f"\nProduto {nome} removido com sucesso!\n")
    else:
        print(f"\nProduto {nome} não encontrado no estoque.\n")

def listar_produtos():
    mostrar_estoque()
    input("Pressione Enter para continuar...")

def atualizar_produto():
    mostrar_estoque()
    nome = str(input("Digite o nome do produto que deseja atualizar: "))
    if nome in estoque["nome"]:
        index = estoque["nome"].index(nome)
        novo_nome = str(input("Digite o novo nome do produto: "))
        print("\nPreço atual:", estoque["preco"][index], "Reais.")
        novo_preco = float(input("Digite o novo preço do produto: "))
        print("\nQuantidade atual:", estoque["quantidade"][index])
        nova_quantidade = int(input("Digite a nova quantidade de produto: "))
        estoque["nome"][index] = novo_nome
        estoque["preco"][index] = novo_preco
        estoque["quantidade"][index] = nova_quantidade
        print(f"\nProduto {nome} atualizado com sucesso!\n")
    else:
        print(f"\nProduto {nome} não encontrado no estoque.\n")

def sair():
    print("Saindo do programa...")
    exit()

while True:
    resultado = menu()
    if resultado == "1":
        adicionar_produto()
    elif resultado == "2":
        remover_produto()
    elif resultado == "3":
        listar_produtos()
    elif resultado == "4":
        atualizar_produto()
    elif resultado == "5":
        sair()
    else:
        print("\nOpção inválida. Tente novamente.\n")
