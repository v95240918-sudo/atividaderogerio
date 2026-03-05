def main():
    n1, n2, n3 = ler_numeros()
    menor, meio, maior = ordenar_crescente(n1, n2, n3)
    print("Ordem crescente:", menor, meio, maior)


def ler_numeros():
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))
    n3 = float(input("Digite o terceiro número: "))
    return n1, n2, n3


def ordenar_crescente(n1, n2, n3):
    if n1 <= n2 and n1 <= n3:
        menor = n1
        if n2 <= n3:
            meio = n2
            maior = n3
        else:
            meio = n3
            maior = n2

    elif n2 <= n1 and n2 <= n3:
        menor = n2
        if n1 <= n3:
            meio = n1
            maior = n3
        else:
            meio = n3
            maior = n1

    else:
        menor = n3
        if n1 <= n2:
            meio = n1
            maior = n2
        else:
            meio = n2
            maior = n1

    return menor, meio, maior


main()