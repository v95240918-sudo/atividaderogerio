def main():
    l1, l2, l3 = ler_lados()
    resultado = verificar_triangulo(l1, l2, l3)
    print(resultado)


def ler_lados():
    l1 = float(input("Digite o primeiro lado: "))
    l2 = float(input("Digite o segundo lado: "))
    l3 = float(input("Digite o terceiro lado: "))
    return l1, l2, l3


def verificar_triangulo(l1, l2, l3):
    if l1 <= 0 or l2 <= 0 or l3 <= 0:
        return "Não forma triângulo."

    if l1 + l2 <= l3 or l1 + l3 <= l2 or l2 + l3 <= l1:
        return "Não forma triângulo."

    if l1 == l2 and l2 == l3:
        return "Forma um triângulo equilátero."
    elif l1 == l2 or l1 == l3 or l2 == l3:
        return "Forma um triângulo isósceles."
    else:
        return "Forma um triângulo escaleno."


main()
