import random
for coluna in range(1, 6):
    print("Coluna", coluna)
    for linha in range(1, 6):
        num_sorteado = random.randint(1, 99)
        print(f"Coluno {coluna}, linha {linha}, numero sorteado = {num_sorteado}")