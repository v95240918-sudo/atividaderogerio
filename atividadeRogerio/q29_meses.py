# Leia um número inteiro de meses e converta para
# anos e meses
# ---------------------------------------------------------
meses_totais = int(input("Digite o número de meses: "))

anos = meses_totais // 12
meses_restantes = meses_totais % 12

print("Anos:", anos)
print("Meses:", meses_restantes)