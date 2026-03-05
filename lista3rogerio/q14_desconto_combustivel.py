def main():
    litros = float(input("Quantidade de litros: "))
    tipo = input("Tipo de combustível (A-álcool, G-gasolina): ")

    if tipo == "A":
        preco = 1.90
        if litros <= 20:
            desconto = 0.03
        else:
            desconto = 0.05
    elif tipo == "G":
        preco = 2.50
        if litros <= 20:
            desconto = 0.04
        else:
            desconto = 0.06
    else:
        print("Tipo inválido")
        return

    total = litros * preco
    valor_desconto = total * desconto
    valor_pagar = total - valor_desconto

    print("Valor a pagar:", valor_pagar)

main()