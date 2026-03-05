# Leia três números inteiros e escreva-os em ordem crescente
# ---------------------------------------------------------
numero_1 = int(input("Digite o primeiro número: "))
numero_2 = int(input("Digite o segundo número: "))
numero_3 = int(input("Digite o terceiro número: "))

numeros_ordenados = sorted([numero_1, numero_2, numero_3])

print("Ordem crescente:", numeros_ordenados)