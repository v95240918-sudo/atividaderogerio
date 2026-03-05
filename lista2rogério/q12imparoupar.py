def main():
    numero = ler_numero()
    resultado = verificar_par_impar(numero)
    print(resultado)


def ler_numero():
    numero = int(input("Digite um número inteiro: "))
    return numero


def verificar_par_impar(numero):
    if numero % 2 == 0:
        return "O número é par."
    else:
        return "O número é ímpar."


main()