# Calcule o gasto de dinheiro de um fumante
# Entradas:
# - anos fumando
# - cigarros por dia
# - valor da carteira (20 cigarros)

anos_fumando = int(input("Digite o número de anos fumando: "))
cigarros_por_dia = int(input("Digite o número de cigarros por dia: "))
valor_carteira = float(input("Digite o valor da carteira: "))

total_dias = anos_fumando * 365
total_cigarros = total_dias * cigarros_por_dia
total_carteiras = total_cigarros / 20

gasto_total = total_carteiras * valor_carteira

print("Gasto total com cigarros: R$", gasto_total)