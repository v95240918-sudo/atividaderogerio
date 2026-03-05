# Leia um valor inteiro em metros e converta para
# quilômetros e metros
# ---------------------------------------------------------

metros_totais = int(input("Digite o valor em metros: "))

quilometros = metros_totais // 1000
metros_restantes = metros_totais % 1000

print("Quilômetros:", quilometros)
print("Metros:", metros_restantes)