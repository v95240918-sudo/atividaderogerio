def main():
    opcao, num1, num2, num3 = ler_valores()
    resultado = escolher_numero(opcao, num1, num2, num3)
    print("Resultado:", resultado)


def ler_valores():
    opcao = int(input("Digite a opção (1, 2 ou 3): "))
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    num3 = float(input("Digite o terceiro número: "))
    return opcao, num1, num2, num3


def escolher_numero(opcao, num1, num2, num3):
    if opcao == 1:
        return num1
    elif opcao == 2:
        return num2
    elif opcao == 3:
        return num3
    else:
        return "Opção inválida."


main()