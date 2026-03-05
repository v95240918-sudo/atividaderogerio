def main():
    numero = int(input("Digite um número menor que 1000: "))

    centenas = numero // 100
    dezenas = (numero % 100) // 10
    unidades = numero % 10

    if centenas > 0:
        print(centenas, "centena(s)", end=" ")
    if dezenas > 0:
        print(dezenas, "dezena(s)", end=" ")
    if unidades > 0:
        print(unidades, "unidade(s)")

main()