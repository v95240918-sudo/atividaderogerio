def main():
    d1 = ler_data()
    d2 = ler_data()
    comparar_datas(d1, d2)


def ler_data():
    return (
        int(input("Dia: ")),
        int(input("Mês: ")),
        int(input("Ano: "))
    )


def comparar_datas(d1, d2):
    if d1[2] > d2[2] or (d1[2] == d2[2] and (d1[1] > d2[1] or (d1[1] == d2[1] and d1[0] > d2[0]))):
        print("Primeira data é mais recente")
    else:
        print("Segunda data é mais recente")


main()