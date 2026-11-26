matriz = []
print("Digite numeros separados por ESPAÇO.")
print("ENTER sem nada para terminar.\n")
while True:
    linha_usuario = input(f"Digite a linha {len(matriz) + 1}: ").strip()
    if not list(linha_usuario):
        break
    try:
        linha_numeros = [float(x) if '.' in x else int(x) for x in linha_usuario.split()]
        matriz.append(linha_numeros)
    except ValueError:
        print("Erro: Digite apenas números válidos separados por espaço.")
linhas = len(matriz)
colunas = len(matriz[0])
iguais = linhas == colunas
print(iguais)
