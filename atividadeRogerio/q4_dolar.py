# Leia o valor em dólar e a cotação e converta para real
valor_dolar = float(input("Digite o valor em dólar: "))
cotacao = float(input("Digite a cotação do dólar: "))

valor_real = valor_dolar * cotacao

print("Valor em reais: R$", valor_real)
