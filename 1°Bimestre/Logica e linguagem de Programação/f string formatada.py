#f string formatada
n1 = 6.5
n2 = 7.4
mensagem = f" Nota1 = {n1}, Nota2 = {n2} e Media Final = {(n1 + n2) / 2}"
print(mensagem)

media = (n1 + n2) / 2
mensagem = f"Media final arredondada = {media: 1f}"
print(mensagem)