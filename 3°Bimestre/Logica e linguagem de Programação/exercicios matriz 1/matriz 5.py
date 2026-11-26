matriz = [
    [40, 13, 21],
    [5, 76, 84],
    [7, 36, 5]
]
maximo = 0
menor = 67456754376835468743687543547
for i in range(3):
    for j in range(3):
        if matriz[i][j] > maximo:
            maximo = matriz[i][j]
        if matriz[i][j] < menor:
            menor = matriz[i][j]
print("Maximo:", maximo)
print("Minimo:", menor)