def apresentar(nome , idade=18):
    print("Meu nome é", nome, "e tenho", idade, "anos")
nome = input("Qual seu nome? ")
idade = input("Qual sua idade? ")
if idade == "":
    apresentar(nome)
else:
    apresentar(nome, idade)