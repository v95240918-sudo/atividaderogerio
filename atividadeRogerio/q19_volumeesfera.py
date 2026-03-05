# Calcule o volume de uma esfera
# Fórmula: V = (4 * pi * r³) / 3
# ---------------------------------------------------------

import math

raio = float(input("Digite o valor do raio: "))

volume = (4 * math.pi * (raio ** 3)) / 3

print("Volume da esfera:", volume)