import random
num_secreto = random.randint(1, 100)
num_digitado = int(input("Digite um numero: "))
tentativa = 1

while num_secreto != num_digitado:
    if num_secreto > num_digitado:
        print("\nO numero é MAIOR que o numero digitado")
    else:
        print("\nO numero é MENOR que o numero digitado")
    num_digitado = int(input("\nDigite outro numero: "))
    tentativa = tentativa + 1
    
print("\nVoce acertou em:", tentativa, "tentativas. Numero secreto:", num_secreto)
print(f"\nVoce acertou em: {tentativa} tentativas. Numero secreto: {num_secreto}")