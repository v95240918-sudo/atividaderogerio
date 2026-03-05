def main():
    p1 = float(input("Preço do primeiro produto: "))
    p2 = float(input("Preço do segundo produto: "))
    p3 = float(input("Preço do terceiro produto: "))

    if p1 <= p2 and p1 <= p3:
        print("Compre o primeiro produto")
    elif p2 <= p1 and p2 <= p3:
        print("Compre o segundo produto")
    else:
        print("Compre o terceiro produto")

main()