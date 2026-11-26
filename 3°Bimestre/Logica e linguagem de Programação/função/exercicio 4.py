def estatisticas(lista):
    if len(lista) == 0:
        return 0, 0, 0
    maior = lista[0]
    menor = lista[0]
    soma = 0
    for numero in lista:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
        soma = soma + numero
    media = soma / len(lista)
    return maior, menor, media
meus_numeros = [10, 5, 20, 8, 12]
maior_num, menor_num, media_num = estatisticas(meus_numeros)
print("Maior número:", maior_num)
print("Menor número:", menor_num)
print("Média dos valores:", media_num)