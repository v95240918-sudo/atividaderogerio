def main():
    dia_atual, mes_atual, ano_atual = ler_data_atual()
    dia_nasc, mes_nasc, ano_nasc = ler_data_nascimento()
    idade = calcular_idade(dia_atual, mes_atual, ano_atual, dia_nasc, mes_nasc, ano_nasc)
    print("Idade:", idade, "anos")


def ler_data_atual():
    dia = int(input("Digite o dia atual: "))
    mes = int(input("Digite o mês atual: "))
    ano = int(input("Digite o ano atual: "))
    return dia, mes, ano


def ler_data_nascimento():
    dia = int(input("Digite o dia de nascimento: "))
    mes = int(input("Digite o mês de nascimento: "))
    ano = int(input("Digite o ano de nascimento: "))
    return dia, mes, ano


def calcular_idade(dia_atual, mes_atual, ano_atual, dia_nasc, mes_nasc, ano_nasc):
    idade = ano_atual - ano_nasc

    if mes_atual < mes_nasc:
        idade -= 1
    elif mes_atual == mes_nasc and dia_atual < dia_nasc:
        idade -= 1

    return idade


main()