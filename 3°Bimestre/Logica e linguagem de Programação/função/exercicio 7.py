def calcular(operacao, *numeros):
    if not numeros:
        return "Erro: Nenhum número foi fornecido."
    if operacao == "soma":
        return sum(numeros)
    elif operacao == "media":
        return sum(numeros) / len(numeros)
    elif operacao == "maior":
        return max(numeros)
    else:
        return "Erro: Operação inválida!"
operacao = input("Escolha entre (soma, media, maior): ")
entrada = input("Digite os números separados por espaço (ex: 5 10 15): ")
numeros = [float(x) for x in entrada.split()]
resultado = calcular(operacao, *numeros)
print("O resultado é:", resultado)