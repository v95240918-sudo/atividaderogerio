def main():
    tipo = input("Tipo de carne (File, Alcatra, Picanha): ")
    quantidade = float(input("Quantidade em Kg: "))
    pagamento = input("Pagamento no cartão Tabajara? (S/N): ")

    if tipo == "File":
        if quantidade <= 5:
            preco = 4.90
        else:
            preco = 5.80
    elif tipo == "Alcatra":
        if quantidade <= 5:
            preco = 5.90
        else:
            preco = 6.80
    elif tipo == "Picanha":
        if quantidade <= 5:
            preco = 6.90
        else:
            preco = 7.80
    else:
        print("Tipo inválido")
        return

    total = quantidade * preco
    desconto = 0

    if pagamento == "S":
        desconto = total * 0.05

    valor_final = total - desconto

    print("Tipo:", tipo)
    print("Quantidade:", quantidade, "Kg")
    print("Preço total:", total)
    print("Tipo de pagamento:", pagamento)
    print("Valor do desconto:", desconto)
    print("Valor a pagar:", valor_final)

main()