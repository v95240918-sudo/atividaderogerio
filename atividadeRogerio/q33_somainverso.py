# Leia um número inteiro de 3 dígitos e calcule
# a soma do número com seu inverso
# ---------------------------------------------------------
numero = int(input("Digite um número inteiro de 3 dígitos: "))

centena = numero // 100
dezena = (numero % 100) // 10
unidade = numero % 10

inverso = (unidade * 100) + (dezena * 10) + centena

soma = numero + inverso

print("Soma do número com seu inverso:", soma)