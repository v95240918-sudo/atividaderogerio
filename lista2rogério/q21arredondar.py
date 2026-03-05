def main():
    numero = float(input("Digite um número: "))
    parte_inteira = int(numero)
    parte_decimal = numero - parte_inteira
    if parte_decimal >= 0.5:
        print(parte_inteira + 1)
    else:
        print(parte_inteira)


main()