matriz = [
    [40, 13, 21],
    [5, 76, 84],
    [7, 36, 5]
]
soma = 0
for i in range(3):
    for j in range(3):
       soma += matriz[i][j]
print(soma)