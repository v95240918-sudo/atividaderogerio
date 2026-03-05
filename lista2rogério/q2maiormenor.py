def main():
    n1, n2 = ler_numeros()
    menor, maior = verificar_maior_menor(n1, n2)
    print("Menor número:", menor)
    print("Maior número:", maior)


def ler_numeros():
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))
    return n1, n2


def verificar_maior_menor(n1, n2):
    if n1 > n2:
        maior = n1
        menor = n2
    elif n2 > n1:
        maior = n2
        menor = n1
    else:
        maior = n1
        menor = n2
    return menor, maior


main()