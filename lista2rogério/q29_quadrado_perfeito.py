import math

def main():
    numero = int(input("Digite um número de 4 dígitos: "))
    parte1 = numero // 100
    parte2 = numero % 100
    soma = parte1 + parte2
    if soma * soma == numero:
        print("É quadrado perfeito")
    else:
        print("Não é quadrado perfeito")


main()