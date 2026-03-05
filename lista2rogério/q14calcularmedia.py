def main():
    n1, n2, n3, n4, n5 = ler_numeros()
    media = calcular_media(n1, n2, n3, n4, n5)
    escrever_maiores(n1, n2, n3, n4, n5, media)


def ler_numeros():
    return (
        int(input("Digite o primeiro número: ")),
        int(input("Digite o segundo número: ")),
        int(input("Digite o terceiro número: ")),
        int(input("Digite o quarto número: ")),
        int(input("Digite o quinto número: "))
    )


def calcular_media(n1, n2, n3, n4, n5):
    return (n1 + n2 + n3 + n4 + n5) / 5


def escrever_maiores(n1, n2, n3, n4, n5, media):
    print("Média:", media)
    print("Maiores que a média:")
    if n1 > media: print(n1)
    if n2 > media: print(n2)
    if n3 > media: print(n3)
    if n4 > media: print(n4)
    if n5 > media: print(n5)


main()