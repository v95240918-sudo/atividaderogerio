def main():
    a = int(input("Digite o primeiro valor: "))
    b = int(input("Digite o segundo valor: "))
    resto = a % b
    executar_operacao(a, b, resto)


def executar_operacao(a, b, resto):
    if resto == 1:
        print(a + b + resto)
    elif resto == 2:
        print("Primeiro é par" if a % 2 == 0 else "Primeiro é ímpar")
        print("Segundo é par" if b % 2 == 0 else "Segundo é ímpar")
    elif resto == 3:
        print((a + b) * a)
    elif resto == 4:
        if b != 0:
            print((a + b) / b)
    else:
        print(a * a)
        print(b * b)


main()