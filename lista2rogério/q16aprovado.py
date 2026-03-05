def main():
    n1 = float(input("Digite a primeira nota: "))
    n2 = float(input("Digite a segunda nota: "))
    verificar_aprovacao(n1, n2)


def verificar_aprovacao(n1, n2):
    media = (n1 + n2) / 2
    if media >= 7:
        print("Aprovado")
    else:
        exame = float(input("Digite a nota do exame: "))
        media_final = (media + exame) / 2
        if media_final >= 5:
            print("Aprovado")
        else:
            print("Reprovado")


main()