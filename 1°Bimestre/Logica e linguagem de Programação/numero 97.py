#numero 97 primo?
n = int(input("Digite um numero completo maior que 1: "))
div = 2
while div < n - 1:
    if n % div == 0:
        break
    div = div + 1
if (div == n):
    print(f"O numero {n} é primo")
else:
    print(f"O numero {n} não é primo")
    print(f"O primeiro divisor é {div}")
