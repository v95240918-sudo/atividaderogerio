def main():
    a1, a2, a3 = ler_angulos()
    resultado = verificar_triangulo(a1, a2, a3)
    print(resultado)


def ler_angulos():
    a1 = float(input("Digite o primeiro ângulo: "))
    a2 = float(input("Digite o segundo ângulo: "))
    a3 = float(input("Digite o terceiro ângulo: "))
    return a1, a2, a3


def verificar_triangulo(a1, a2, a3):
    if a1 <= 0 or a2 <= 0 or a3 <= 0:
        return "Não forma triângulo."

    if a1 + a2 + a3 != 180:
        return "Não forma triângulo."

    if a1 < 90 and a2 < 90 and a3 < 90:
        return "Forma um triângulo acutângulo."
    elif a1 == 90 or a2 == 90 or a3 == 90:
        return "Forma um triângulo retângulo."
    else:
        return "Forma um triângulo obtusângulo."


main()