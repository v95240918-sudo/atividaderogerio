def main():
    n1, n2, n3 = ler_numeros()
    maior = verificar_maior(n1, n2, n3)
    print("Maior número:", maior)


def ler_numeros():
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))
    n3 = float(input("Digite o terceiro número: "))
    return n1, n2, n3


def verificar_maior(n1, n2, n3):
    if n1 >= n2 and n1 >= n3:
        return n1
    elif n2 >= n1 and n2 >= n3:
        return n2
    else:
        return n3


main()