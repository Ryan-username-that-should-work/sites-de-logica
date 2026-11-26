matriz = [
    [1, 2, 3],
    [564, 734, 234],
]
transposta = [[matriz[j][i] for j in range(len(matriz))] for i in range(len(matriz[0]))]
for linha in transposta:
    print(linha)