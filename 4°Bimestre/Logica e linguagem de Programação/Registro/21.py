lista_nomes = []
lista_precos = []
def cadastrar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: "))
    print("Produto cadastrado com sucesso!")
    return nome, preco
def mostrarMenu():
    print("\n---------------MENU---------------")
    print("1 - Ver Mensagens")
    print("2 - Cadastrar produto")
    print("3 - Consultar produto")
    print("4 - Listar todos os produtos")
    print("0 - Saida")
def mensagem():
    print("""\nBom dia, salhinha legal
Mateus Jorge diz que é o melhor""")

continuar = True
while continuar:
    mostrarMenu()
    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        mensagem()
    elif opcao == "2":
        nome, preco = cadastrar_produto()
        lista_nomes.append(nome)
        lista_precos.append(preco)
    elif opcao == "3":
        busca = input("Digite o nome do produto para consultar: ")
        if busca in lista_nomes:
            indice = lista_nomes.index(busca)
            print(f"\nProduto encontrado!")
            print(f"Produto: {lista_nomes[indice]}")
            print(f"Preço: R$ {lista_precos[indice]:.2f}")
        else:
            print("\nProduto não encontrado.")
    elif opcao == "4":
        print("\n--- PRODUTOS CADASTRADOS ---")
        if not lista_nomes:
            print("Nenhum produto cadastrado ainda.")
        else:
            for i in range(len(lista_nomes)):
                print(f"Produto: {lista_nomes[i]} | Preço: R$ {lista_precos[i]:.2f}")
    elif opcao == "0":
        print("Saindo do programa...")
        continuar = False
    else:
        print("Opção inválida.")
