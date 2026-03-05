def main():
    dn, mn, an = ler_data()
    da, ma, aa = ler_data()
    idade = aa - an
    if ma < mn or (ma == mn and da < dn):
        idade -= 1
    print("Idade:", idade, "anos")


def ler_data():
    return int(input("Dia: ")), int(input("Mês: ")), int(input("Ano: "))


main()