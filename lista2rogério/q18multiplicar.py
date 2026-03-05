def main():
    v1 = float(input("Digite o primeiro valor: "))
    v2 = float(input("Digite o segundo valor: "))
    op = int(input("Digite a operação (1-4): "))
    calcular(v1, v2, op)


def calcular(v1, v2, op):
    if op == 1:
        print(v1 + v2)
    elif op == 2:
        print(v1 - v2)
    elif op == 3:
        print(v1 * v2)
    elif op == 4:
        if v2 != 0:
            print(v1 / v2)


main()