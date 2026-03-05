# Leia uma velocidade em m/s e converta para km/h
# Fórmula: km/h = m/s * 3.6

velocidade_ms = float(input("Digite a velocidade em m/s: "))
velocidade_kmh = velocidade_ms * 3.6

print(f"{velocidade_ms} m/s = {velocidade_kmh} km/h")
# 60km/h = 60 * 1000 / 3600 m/s
print(f"60 km/h = {60 * 1000/3600} m/s")

