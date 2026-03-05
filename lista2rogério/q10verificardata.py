def main():
    dia, mes, ano = ler_data()
    resultado = verificar_data(dia, mes, ano)
    print(resultado)


def ler_data():
    dia = int(input("Digite o dia: "))
    mes = int(input("Digite o mês: "))
    ano = int(input("Digite o ano: "))
    return dia, mes, ano


def verificar_data(dia, mes, ano):

    if ano <= 0:
        return "Data inválida."

    if mes < 1 or mes > 12:
        return "Data inválida."

    if dia < 1:
        return "Data inválida."

    # meses com 31 dias
    if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
        if dia <= 31:
            return "Data válida."
        else:
            return "Data inválida."

    # meses com 30 dias
    elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
        if dia <= 30:
            return "Data válida."
        else:
            return "Data inválida."

    # fevereiro
    elif mes == 2:
        if dia <= 28:
            return "Data válida."
        else:
            return "Data inválida."


main()