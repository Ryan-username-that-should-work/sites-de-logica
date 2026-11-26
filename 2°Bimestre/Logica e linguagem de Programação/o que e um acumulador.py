#o que e um acumulador

acumulador = 0

valor = float(input("Digite o valor do primeiro produto: "))
acumulador = acumulador + valor
valor = float(input("Digite o valor segundo produto: "))
acumulador = acumulador + valor
valor = float(input("Digite o valor terceiro produto: "))
acumulador = acumulador + valor

print("Valor dos produtos: ", acumulador)