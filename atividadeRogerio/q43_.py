    a = float(input("Digite o valor de a: "))
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))

    d = float(input("Digite o valor de d: "))
    e = float(input("Digite o valor de e: "))
    f = float(input("Digite o valor de f: "))

    determinante = (a * e) - (b * d)

    x = ((c * e) - (b * f)) / determinante
    y = ((a * f) - (c * d)) / determinante

    print("Valor de x:", x)
    print("Valor de y:", y)