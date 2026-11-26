matriz = [
    [4, 5, 6]
]
escalar = int(input("Digite um número inteiro (escalar): "))
matriz_resultante = []
for linha in matriz:
    nova_linha = []
    for elemento in linha:
        nova_linha.append(elemento * escalar)
    matriz_resultante.append(nova_linha)
print("Matriz resultante:")
for linha in matriz_resultante:
    print(linha)