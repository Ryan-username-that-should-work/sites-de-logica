matriz_A = [[4, 5, 6]]
matriz_B = [[11, 12]]
resultado = [[0, 0]]
for i in range(2):
    for j in range(2):
        for k in range(3):
            resultado[i][j] += matriz_A[i][k] * matriz_B[k][j]
print("Resultado da multiplicação:")
for linha in resultado:
    print(linha)