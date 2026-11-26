nomes = ["Ryan", "Bia", "Maria", "Thauane"]
notas = [9.3, 2.7, 8.5, 6.8]
i = 0
soma_notas = 0
maior_nota  = 0
aluno_maior = 0
while i < len(nomes) and len(notas):
    soma_notas = soma_notas + notas[i]
    if notas[i] > maior_nota:
        maior_nota = notas[i]
        aluno_maior = nomes[i]
    if notas[i] > 7:
        print(nomes[i], "aprovado com nota: ", notas[i])
    elif notas[i] >= 5 and  7:
        print(nomes[i], "recuperação com nota: ", notas[i])
    elif notas[i] < 5:
        print(nomes[i], "reprovado com nota: ", notas[i])
    i = i + 1
media = soma_notas / len(notas)
print("A média da turma é:", media)
print("A maior nota foi do(a)", aluno_maior, "com a nota:", maior_nota)