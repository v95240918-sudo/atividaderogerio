# Leia três números inteiros positivos A, B e C
# ---------------------------------------------------------
valor_a = int(input("Digite o valor de A: "))
valor_b = int(input("Digite o valor de B: "))
valor_c = int(input("Digite o valor de C: "))

valor_r = (valor_a + valor_b) ** 2
valor_s = (valor_b + valor_c) ** 2

valor_d = (valor_r + valor_s) / 2

print("Resultado D:", valor_d)