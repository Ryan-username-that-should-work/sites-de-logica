#"Evoluindo na programação em Python" 1
num = int(input("Digite um numero inteiro maior que 1: "))
div = 2

while (div < num):
    if (num % div == 0):
        break
    div += 1
    
if (div == num):
    print(f"O numero {num} é primo")
else:
    print(f"O numero {num} não é primo")
    print(f"O numero {num} é divisivel por {div}")
    print(f"Prova: {num} / {div} = {num}/{div}")