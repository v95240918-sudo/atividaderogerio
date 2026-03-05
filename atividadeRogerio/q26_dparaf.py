# Leia um número inteiro de dias e converta para
# semanas e dias
# ---------------------------------------------------------
dias_totais = int(input("Digite o número de dias: "))

semanas = dias_totais // 7
dias_restantes = dias_totais % 7

print("Semanas:", semanas)
print("Dias:", dias_restantes)