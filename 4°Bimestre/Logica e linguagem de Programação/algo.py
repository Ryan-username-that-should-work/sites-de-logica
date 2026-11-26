pontos = 0
pergunta1 = input("1. Você acha que no futuro os robôs vão fazer toda a nossa lição de casa?: ")
if pergunta1.lower() == "sim":
    pontos = pontos + 1
    print("Resposta otimista! Mas lembre-se: exercitar o cérebro ainda é importante.")
else:
    print("Boa! Manter o cérebro ativo é o nosso superpoder contra as máquinas.")

pergunta2 = input("2. Uma Inteligência Artificial consegue sentir o sabor de uma pizza de chocolate?: ")
if pergunta2.lower() == "nao":
    pontos = pontos + 1
    print("Exato! Nós processamos dados, mas vocês humanos ficam com a melhor parte: o sabor!")
else:
    print("Quem dera! Eu só conheço o 'sabor' dos bits e bytes.")

pergunta3 = input("3. Carros voadores serão o principal meio de transporte antes do ano 2050?: ")
if pergunta3.lower() == "sim":
    pontos = pontos + 1
    print("Tomara! Diga adeus ao trânsito e olá para as estradas no céu.")
else:
    print("Pragmático! Talvez os carros autônomos na terra vençam essa corrida primeiro.")

pergunta4 = input("4. Você gostaria de ter um clone digital seu para ir à escola nos dias de frio?: ")
if pergunta4.lower() == "sim":
    pontos = pontos + 1
    print("Justo! Ficar na cama quentinha enquanto o clone estuda parece um bom plano.")
else:
    print("Excelente! Nada substitui a resenha real com os amigos na escola.")

pergunta5 = input("5. Se eu errar uma conta matemática, a culpa é sempre do programador?: ")
if pergunta5.lower() == "sim":
    pontos = pontos + 1
    print("Exatamente! IAs não erram, são os humanos que digitam o código errado! Brincadeira... ou não!")
else:
    print("Obrigado pela confiança! Mas às vezes a gente também se confunde nos loops.")

print(f"Você marcou um total de: {pontos} pontos!")