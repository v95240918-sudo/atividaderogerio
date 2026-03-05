def main():
    n1, n2, n3 = ler_numeros()
    quantidade = verificar_iguais(n1, n2, n3)
    print("Quantidade de números iguais:", quantidade)


def ler_numeros():
    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))
    n3 = int(input("Digite o terceiro número: "))
    return n1, n2, n3


def verificar_iguais(n1, n2, n3):
    if n1 == n2 and n2 == n3:
        return 3
    elif n1 == n2 or n1 == n3 or n2 == n3:
        return 2
    else:
        return 0


main()