# Leia duas frações e calcule a soma
# Resultado deve ser apresentado como fração
# ---------------------------------------------------------
numerador_1 = int(input("Digite o numerador da primeira fração: "))
denominador_1 = int(input("Digite o denominador da primeira fração: "))

numerador_2 = int(input("Digite o numerador da segunda fração: "))
denominador_2 = int(input("Digite o denominador da segunda fração: "))

numerador_resultado = (numerador_1 * denominador_2) + (numerador_2 * denominador_1)
denominador_resultado = denominador_1 * denominador_2

print("Soma das frações:", numerador_resultado, "/", denominador_resultado)