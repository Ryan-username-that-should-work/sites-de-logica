aviso_1 = "LearnNow informa: seu prazo de entrega vence em 3 dias."
aviso_2 = "LearnNow informa: atividade enviada com sucesso."
aviso_3 = "Atenção: o prazo foi encerrado. Contate o suporte LearnNow."

# 2. Verificação com operador "in"
print("prazo" in aviso_1)  # Esperado: True
print("prazo" in aviso_2)  # Esperado: False
print("prazo" in aviso_3)  # Esperado: True

# 3. Localizando com find()
print(aviso_1.find("LearnNow"))  # Retorna o índice da 1ª ocorrência
print(aviso_2.find("LearnNow"))  # Retorna o índice da 1ª ocorrência
print(aviso_3.find("LearnNow"))  # Retorna o índice da 1ª ocorrência

# 4. Substituindo com replace()
aviso_1_corrigido = aviso_1.replace("LearnNow", "EduTech")
aviso_2_corrigido = aviso_2.replace("LearnNow", "EduTech")
aviso_3_corrigido = aviso_3.replace("LearnNow", "EduTech")

print(aviso_1_corrigido)
print(aviso_2_corrigido)
print(aviso_3_corrigido)

avisos = [aviso_1, aviso_2, aviso_3]

for aviso in avisos:
    aviso_atualizado = aviso.replace("LearnNow", "EduTech")
    prazo_posicao = aviso_atualizado.find("prazo")
    if prazo_posicao != -1:
        print(f"[PEDAGÓGICO] Prazo encontrado na posição {prazo_posicao}:")
    print(f"[GERAL] {aviso_atualizado}")