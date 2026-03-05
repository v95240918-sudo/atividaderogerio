# Leia a idade de uma pessoa em anos, meses e dias
# e converta tudo para dias
# ---------------------------------------------------------
anos = int(input("Digite os anos: "))
meses = int(input("Digite os meses: "))
dias = int(input("Digite os dias: "))

total_dias = (anos * 365) + (meses * 30) + dias

print("Idade total em dias:", total_dias)