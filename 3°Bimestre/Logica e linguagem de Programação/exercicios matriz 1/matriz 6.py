matriz1 = [[40, 13, 21],[5, 76, 84],[7, 36, 5]]
matriz2 = [[34, 46, 13],[9, 24, 75],[87, 74, 2]]
soma = 0
for i in range(3):
    soma = 0
    for j in range(3):
        soma = 0
        soma = matriz1[i][j] + matriz2[i][j]
        print(soma)