curso = "python para iniciantes"
'''
curso[0] = “P”
'''
curso_corrigido = "P"
for i in range(1, len(curso)):
    curso_corrigido += curso[i]
print(curso)
print(curso_corrigido)