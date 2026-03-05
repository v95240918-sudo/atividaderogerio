def main():
    a = float(input("Lado 1: "))
    b = float(input("Lado 2: "))
    c = float(input("Lado 3: "))

    if a > b and a > c:
        print("Hipotenusa:", a)
        print("Catetos:", b, c)
    elif b > a and b > c:
        print("Hipotenusa:", b)
        print("Catetos:", a, c)
    else:
        print("Hipotenusa:", c)
        print("Catetos:", a, b)


main()