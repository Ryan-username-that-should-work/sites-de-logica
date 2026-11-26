#f string
aluno = "Ryan"
num_aluno = 37
mensagem = "O aluno {0} é o numero {1} na chamada" .format(aluno, num_aluno)
print(mensagem)
print( "O aluno {0} é o numero {1} na chamada" .format(aluno, num_aluno))

print("\n", end=" ")

#usando f string
mensagem= f"O aluno {aluno} é o numero {num_aluno} na chamada"
print(mensagem)