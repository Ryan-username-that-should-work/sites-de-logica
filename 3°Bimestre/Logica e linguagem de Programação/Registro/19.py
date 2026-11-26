'''
O cardapio e cada ingrediente com seu preço
'''
ingredientes_disponiveis = {
    "Pão Brioche": 4.00,
    "Pão Australiano": 4.50,
    "Hambúrguer de Costela (180g)": 12.00,
    "Hambúrguer Vegano (150g)": 10.00,
    "Queijo Cheddar": 3.00,
    "Queijo Prato": 3.00,
    "Bacon Crocante": 4.00,
    "Salada (Alface e Tomate)": 2.00,
    "Maionese da Casa": 1.50
}
'''
Mostrar o usuaro o cardapio/ingredientes
Montar o pedido do usuario e calcular o subtotal no momento
'''
def exibir_cardapio():
    print("\n--- INGREDIENTES DISPONÍVEIS ---")
    for index, (ingrediente, preco) in enumerate(ingredientes_disponiveis.items(), start=1):
        print(f"{index}. {ingrediente} - R$ {preco:.2f}")

def montar_pedido():
    print("=== BEM-VINDO AO BUILD-A-BURGER ===")
    exibir_cardapio()
    
    carrinho = []
    total = 0.0
    
    lista_ingredientes = list(ingredientes_disponiveis.keys())

    while True:
        opcao = input("\nDigite o número do ingrediente (ou '0' para finalizar): ")
        
        if opcao == '0':
            break
        
        if opcao.isdigit():
            idx = int(opcao) - 1
            if 0 <= idx < len(lista_ingredientes):
                item = lista_ingredientes[idx]
                preco = ingredientes_disponiveis[item]
                
                carrinho.append(item)
                total += preco
                print(f"-> {item} adicionado! (Subtotal: R$ {total:.2f})")
            else:
                print("Opção inválida. Escolha um número do cardápio.")
        else:
            print("Entrada inválida. Digite apenas números.")
    '''
    exibir o subtotal do pedido
    '''
    print("\n" + "="*30)
    print("RESUMO DO SEU PEDIDO")
    print("="*30)
    
    if carrinho:
        for item in carrinho:
            print(f"- {item}: R$ {ingredientes_disponiveis[item]:.2f}")
        print("-" * 30)
        print(f"TOTAL A PAGAR: R$ {total:.2f}")
        print("\nPedido enviado para a cozinha com sucesso!")
    else:
        print("Nenhum ingrediente foi selecionado.")
        
if __name__ == "__main__":
    montar_pedido()