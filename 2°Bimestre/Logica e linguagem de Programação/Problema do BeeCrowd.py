# S12A2 - Problema do BeeCrowd

N = int(input('N: '))
for i in range(N):
    linha = ""
    for j in range(N):
        # Verifica se está na diagonal secundária PRIMEIRO
        if i + j == N - 1:
            linha += "2"
        # Depois, verifica se está na diagonal principal
        elif i == j:
            linha += "1"
        # Caso contrário, preenche com 3
        else:
            linha += "3"
    print(linha)
