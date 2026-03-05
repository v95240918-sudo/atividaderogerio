# Leia dois números inteiros e calcule quociente e resto
# ---------------------------------------------------------
dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

quociente = dividendo // divisor
resto = dividendo % divisor

print("Quociente:", quociente)
print("Resto:", resto)