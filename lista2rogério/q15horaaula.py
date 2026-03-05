def main():
    h1, v1, h2, v2 = ler_dados()
    comparar_salarios(h1, v1, h2, v2)


def ler_dados():
    h1 = float(input("Horas professor 1: "))
    v1 = float(input("Valor hora professor 1: "))
    h2 = float(input("Horas professor 2: "))
    v2 = float(input("Valor hora professor 2: "))
    return h1, v1, h2, v2


def comparar_salarios(h1, v1, h2, v2):
    s1 = h1 * v1
    s2 = h2 * v2
    if s1 > s2:
        print("Professor 1 tem maior salário.")
    elif s2 > s1:
        print("Professor 2 tem maior salário.")
    else:
        print("Salários iguais.")


main()