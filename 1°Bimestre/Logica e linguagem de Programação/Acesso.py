senha = "4158"
nome = "Ryan"
n_dig = input("Digite seu nome: ")
if n_dig == nome:
    s_dig = input("Digite a senha: ")
    if s_dig == senha:
        print("Acesso permitido!")
    else:
        print("Acesso negado!")
else:
    print("Nome errado!")