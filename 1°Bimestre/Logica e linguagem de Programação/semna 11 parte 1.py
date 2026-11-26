'''

numeros = [10, 20, 30, 40]

print(numeros[0])
print(numeros[2])

'''
'''

numeros = [10, 20, 30]

numeros[1] = 99

print(numeros)

'''
'''

numeros = [5, 8, 2, 9]

for numero in numeros:
    print(numero)

'''
'''

numeros = [5, 8, 2, 9]

for i in range(len(numeros)):
    print(f'Posição {i} = {numeros[i]}')

'''
'''

numeros = [1, 2, 3]

numeros.append(4)

print(numeros)

'''
'''

numeros = [1, 2, 3, 4]

numeros.remove(3)

print(numeros)

'''
'''

numeros = [1, 2, 3, 4]

numeros.pop(3)

print(numeros)

'''
'''

numeros = [10, 20, 30]

print(len(numeros))

'''
'''

nomes = []

nomes.append("Carlos")
nomes.append("Ana")

print(nomes)

'''


numeros = []

for i in range(5):
    valor = int(input("Digite um número: "))
    numeros.append(valor)

print("Valores digitados:")

for numero in numeros:
    print(numero)

