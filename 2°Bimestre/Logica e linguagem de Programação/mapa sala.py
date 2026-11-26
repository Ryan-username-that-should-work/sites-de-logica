# Cria uma matriz com 6 fileiras e 7 carteiras

sala = []

for linha in range(6):
    sala.append([""] * 7)

print("Digite os nomes dos alunos.")
print("Para encerrar, digite FIM.")

parar = False

for linha in range(6):
    for coluna in range(6):

        nome = input(f"Aluno para a carteira [{linha}][{coluna}]: ")

        if nome.upper() == "FIM":
            parar = True
            break

        sala[linha][coluna] = nome

    if parar:
        break

print("\nMapa da sala:\n")

for linha in sala:
    print(linha)
