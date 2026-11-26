n1 = float(input("Digite o numero: "))
ope = input("Qual operação: ")
n2 = float(input("Digite outro numero; "))
if ope == "+":
    res = n1 + n2
    print("A soma dos numeros:", res)
elif ope == "-":
    res = n1 - n2
    print("A subtração dos numeros:", res)
elif ope == "/":
    res = n1 / n2
    print("A divisão dos numeros:", res)
elif ope == "*":
    res = n1 * n2
    print("A multiplicação dos numeros:", res)
elif ope == "**":
    res = n1 ** n2
    print("O elevado dos numeros:", res)
else:
    print("Você fez algo errado")