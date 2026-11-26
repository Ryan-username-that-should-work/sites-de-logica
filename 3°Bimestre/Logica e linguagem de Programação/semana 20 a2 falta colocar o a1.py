conteudo = """produto,categoria,valor
Notebook,Eletronico,3200.00
Caderno,Papelaria,15.50
Smartphone,Eletronico,1800.00
Caneta,Papelaria,3.00
Tablet,Eletronico,950.00
Mochila,Acessorio,189.90
Fone de Ouvido,Eletronico,299.00
"""
with open("vendas.csv", "w", encoding="utf-8") as f:
    f.write(conteudo)
print("Arquivo criado com sucesso!")
total_vendas = 0
with open("vendas.csv", "r", encoding="utf-8") as f:
    next(f) # pula o cabeçalho
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        total_vendas += 1
print(f"Total de vendas: {total_vendas}")
print("Produtos eletrônicos:")
with open("vendas.csv","r",encoding="utf-8") as f:
    next(f) #pula o cabeçalho
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        campos = linha.split(",")
        produto = campos[0]
        categoria = campos[1]
        if categoria == "Eletronico":
            print(f" - {produto}")
total = 0
with open("vendas.csv","r",encoding="utf-8") as f:
    next(f) #pula o cabeçalho
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        campos = linha.split(",")
        valor = float(campos[2])
        total += valor
print(f"Total arrecadado: R$ {total:.2f}")
total_vendas = 0
total_valor = 0.0
eletronicos = []
with open("vendas.csv","r",encoding="utf-8") as f:
    next(f) #pula o cabeçalho
    for linha in f:
        linha = linha.strip()
        if not linha:
            continue
        campos = linha.split(",")
        produto = campos[0]
        categoria = campos[1]
        valor = float(campos[2])
total_vendas += 1
    total_valor += valor
    if categoria == "Eletronico":
        eletronicos.append(produto)
print(f"