# Leia a idade de uma pessoa expressa em dias
# e converta para anos, meses e dias
# ---------------------------------------------------------
dias_totais = int(input("Digite a idade em dias: "))

anos = dias_totais // 365
meses = (dias_totais % 365) // 30
dias = (dias_totais % 365) % 30

print("Anos:", anos)
print("Meses:", meses)
print("Dias:", dias)