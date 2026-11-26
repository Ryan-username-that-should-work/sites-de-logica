# S12A4 – Teste no tabuleiro do jogo

tabuleiro = [
    ["o", "o", "x"],
    ["o", "x", "o"],
    ["x", "o", "o"]
]

for linha in tabuleiro:
    print(linha)

venceu = False

# VERIFICA LINHAS
for l in tabuleiro:
    if l[0] == l[1] and \
       l[1] == l[2] and \
       l[0] != ".":
        venceu = True

# VERIFICA COLUNAS
for c in range(3):
    if tabuleiro[0][c] == tabuleiro[1][c] and \
       tabuleiro[1][c] == tabuleiro[2][c] and \
       tabuleiro[0][c] != ".":
        venceu = True

# RESULTADO
if venceu == True:
    print('\nGanhou')
else:
    print('\nNão ganhou')