# Leia um número inteiro de segundos e converta para
# horas, minutos e segundos
# ---------------------------------------------------------

segundos_totais = int(input("Digite o número de segundos: "))

horas = segundos_totais // 3600
minutos = (segundos_totais % 3600) // 60
segundos = segundos_totais % 60

print("Horas:", horas)
print("Minutos:", minutos)
print("Segundos:", segundos)