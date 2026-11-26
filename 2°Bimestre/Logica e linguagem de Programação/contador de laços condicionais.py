#contador de laços condicionais

acumulador = 0
while  (0 == 0):
    produto = input("Digite o nome do produto: ")
    if (produto == "fim"):
        break
    valor = float(input("Digite o preço do produto: "))
    acumulador = acumulador + valor
print("O preço final é R$: ", acumulador)
print(f"O preço final é R$: {acumulador:.2f}")