def main():
    numero = ler_numero()
    resultado = verificar_primo(numero)
    print(resultado)


def ler_numero():
    numero = int(input("Digite um número entre 0 e 100: "))
    return numero


def verificar_primo(numero):
    if numero < 2:
        return "Não é primo."

    divisor = 2
    while divisor < numero:
        if numero % divisor == 0:
            return "Não é primo."
        divisor += 1

    return "É primo."


main()