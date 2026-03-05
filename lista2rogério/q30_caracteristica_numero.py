def main():
    numero = int(input("Digite um número de 4 dígitos: "))
    parte1 = numero // 100
    parte2 = numero % 100
    soma = parte1 + parte2
    if soma * soma == numero:
        print("Obedece à característica")
    else:
        print("Não obedece à característica")


main()