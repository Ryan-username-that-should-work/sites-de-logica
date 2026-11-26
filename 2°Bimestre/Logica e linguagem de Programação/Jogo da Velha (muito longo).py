# S12A4 - Jogo da Velha

tabuleiro = [
    [".", ".", "."],
    [".", ".", "."],
    [".", ".", "."]
]

jogador = "X"
venceu = False

for rodada in range(9):

    print("\nTabuleiro:")

    for linha in tabuleiro:
        print(" ".join(linha))

    print(f"\nJogador da vez: {jogador}")

    posicao = int(input("Escolha uma posição de 1 a 9: "))

    # Validação do intervalo
    if posicao < 1 or posicao > 9:
        print("Posição inválida!")
        continue

    linha = (posicao - 1) // 3
    coluna = (posicao - 1) % 3

    # Verifica se está ocupada
    if tabuleiro[linha][coluna] != ".":
        print("Posição ocupada!")
        continue

    # Faz a jogada
    tabuleiro[linha][coluna] = jogador

    # ===== VERIFICA LINHAS =====
    for l in tabuleiro:

        if l[0] == l[1] and \
           l[1] == l[2] and \
           l[0] != ".":

            venceu = True

    # ===== VERIFICA COLUNAS =====
    for c in range(3):

        if tabuleiro[0][c] == tabuleiro[1][c] and \
           tabuleiro[1][c] == tabuleiro[2][c] and \
           tabuleiro[0][c] != ".":

            venceu = True

    # ===== DIAGONAL PRINCIPAL =====
    if tabuleiro[0][0] == tabuleiro[1][1] and \
       tabuleiro[1][1] == tabuleiro[2][2] and \
       tabuleiro[0][0] != ".":

        venceu = True

    # ===== DIAGONAL SECUNDÁRIA =====
    if tabuleiro[0][2] == tabuleiro[1][1] and \
       tabuleiro[1][1] == tabuleiro[2][0] and \
       tabuleiro[0][2] != ".":

        venceu = True

    # ===== RESULTADO =====
    if venceu:

        print("\nTabuleiro final:")

        for linha in tabuleiro:
            print(" ".join(linha))

        print(f"\nJogador {jogador} venceu!")
        break

    # Troca jogador
    if jogador == "X":
        jogador = "O"
    else:
        jogador = "X"

# Empate
if venceu == False:
    print("\nEmpate!")