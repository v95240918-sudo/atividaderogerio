def main():
    altura = float(input("Altura em metros: "))
    peso = float(input("Peso em kg: "))
    imc = peso / (altura * altura)
    if imc < 25:
        print("Peso normal")
    elif imc <= 30:
        print("Obeso")
    else:
        print("Obesidade mórbida")


main()