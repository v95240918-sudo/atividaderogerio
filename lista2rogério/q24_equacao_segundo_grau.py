import math

def main():
    A = float(input("A: "))
    B = float(input("B: "))
    C = float(input("C: "))

    if A == 0:
        print("Coeficiente A inválido")
    else:
        delta = B*B - 4*A*C
        if delta < 0:
            print("Não possui raízes reais")
        else:
            x1 = (-B + math.sqrt(delta)) / (2*A)
            x2 = (-B - math.sqrt(delta)) / (2*A)
            print("Raízes:", x1, x2)


main()