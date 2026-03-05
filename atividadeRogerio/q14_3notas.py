# Leia 3 notas e seus respectivos pesos e calcule a média ponderada
nota_1 = float(input("Digite a primeira nota: "))
peso_1 = float(input("Digite o peso da primeira nota: "))

nota_2 = float(input("Digite a segunda nota: "))
peso_2 = float(input("Digite o peso da segunda nota: "))

nota_3 = float(input("Digite a terceira nota: "))
peso_3 = float(input("Digite o peso da terceira nota: "))

soma_ponderada = (nota_1 * peso_1) + (nota_2 * peso_2) + (nota_3 * peso_3)
soma_pesos = peso_1 + peso_2 + peso_3

media_ponderada = soma_ponderada / soma_pesos

print("Média ponderada:", media_ponderada)