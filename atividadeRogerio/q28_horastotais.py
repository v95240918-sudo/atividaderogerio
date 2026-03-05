# Leia um número inteiro de horas e converta para
# semanas, dias e horas
# ---------------------------------------------------------
horas_totais = int(input("Digite o número de horas: "))

semanas = horas_totais // 168
dias = (horas_totais % 168) // 24
horas_restantes = horas_totais % 24

print("Semanas:", semanas)
print("Dias:", dias)
print("Horas:", horas_restantes)