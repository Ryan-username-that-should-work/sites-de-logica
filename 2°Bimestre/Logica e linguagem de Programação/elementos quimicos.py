#elementos
elementos = {
    "H" : {
        "nome" : "Hidrogenio",
        "num_atomico" : 1,
        "massa" : 1.008
    },
        "O" : {
        "nome" : "Oxigenio",
        "num_atomico" : 8,
        "massa" : 15.999
    }
}
#entrada
sigla = input("Digite a sigla do elemento químico: ").upper()

if sigla in elementos:
    elementos = elementos[sigla]
    print("\n===== Dados do Elemento =====")
    print(f"Sigla: {sigla}")
    print(f"Nome: {elementos['nome']}")
    print(f"Numero atômico: {elementos['num_atomico']}")
    print(f"Massa: {elementos['massa']}")
else:
    print("\n Elemento não encontrado")