def main():
    n1, n2, n3, n4, n5 = ler_numeros()
    menor, maior = verificar_maior_menor(n1, n2, n3, n4, n5)
    print("Menor número:", menor)
    print("Maior número:", maior)


def ler_numeros():
    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))
    n3 = int(input("Digite o terceiro número: "))
    n4 = int(input("Digite o quarto número: "))
    n5 = int(input("Digite o quinto número: "))
    return n1, n2, n3, n4, n5


def verificar_maior_menor(n1, n2, n3, n4, n5):

    # verificando o maior
    if n1 > n2 and n1 > n3 and n1 > n4 and n1 > n5:
        maior = n1
    elif n2 > n1 and n2 > n3 and n2 > n4 and n2 > n5:
        maior = n2
    elif n3 > n1 and n3 > n2 and n3 > n4 and n3 > n5:
        maior = n3
    elif n4 > n1 and n4 > n2 and n4 > n3 and n4 > n5:
        maior = n4
    else:
        maior = n5

    # verificando o menor
    if n1 < n2 and n1 < n3 and n1 < n4 and n1 < n5:
        menor = n1
    elif n2 < n1 and n2 < n3 and n2 < n4 and n2 < n5:
        menor = n2
    elif n3 < n1 and n3 < n2 and n3 < n4 and n3 < n5:
        menor = n3
    elif n4 < n1 and n4 < n2 and n4 < n3 and n4 < n5:
        menor = n4
    else:
        menor = n5

    return menor, maior


main()