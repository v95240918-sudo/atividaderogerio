# Leia o salário de um funcionário e calcule o reajuste
# Salário até 1500: aumento de 20%
# Salário acima de 1500: aumento de 10%
# ---------------------------------------------------------
salario = float(input("Digite o salário do funcionário: "))

if salario <= 1500:
        novo_salario = salario * 1.20
else:
        novo_salario = salario * 1.10

print("Novo salário:", novo_salario)