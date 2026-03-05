# Leia um número inteiro de minutos e converta para
# dias, horas e minutos
# ---------------------------------------------------------
minutos_totais = int(input("Digite o número de minutos: "))

dias = minutos_totais // 1440
horas = (minutos_totais % 1440) // 60
minutos = minutos_totais % 60

print("Dias:", dias)
print("Horas:", horas)
print("Minutos:", minutos)