def main():
    numero = ler_numero()
    resultado = verificar_digitos(numero)
    print(resultado)


def ler_numero():
    numero = int(input("Digite um número de dois dígitos: "))
    return numero


def verificar_digitos(numero):
    dezena = numero // 10
    unidade = numero % 10

    if dezena == unidade:
        return "O algarismo da dezena é igual ao da unidade."
    else:
        return "O algarismo da dezena é diferente do da unidade."


main()