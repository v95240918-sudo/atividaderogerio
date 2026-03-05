# Leia um número inteiro de 4 dígitos e calcule
# a soma de seus dígitos
# ---------------------------------------------------------
numero = int(input("Digite um número inteiro de 4 dígitos: "))

milhar = numero // 1000
centena = (numero % 1000) // 100
dezena = (numero % 100) // 10
unidade = numero % 10

soma = milhar + centena + dezena + unidade

print("Soma dos dígitos:", soma)