def main():
    valor_hora = float(input("Valor da hora: "))
    horas = float(input("Horas trabalhadas no mês: "))

    salario_bruto = valor_hora * horas

    if salario_bruto <= 900:
        ir = 0
        perc_ir = 0
    elif salario_bruto <= 1500:
        ir = salario_bruto * 0.05
        perc_ir = 5
    elif salario_bruto <= 2500:
        ir = salario_bruto * 0.10
        perc_ir = 10
    else:
        ir = salario_bruto * 0.20
        perc_ir = 20

    inss = salario_bruto * 0.10
    fgts = salario_bruto * 0.11
    total_desc = ir + inss
    salario_liquido = salario_bruto - total_desc

    print("Salário Bruto:", salario_bruto)
    print("(-) IR (", perc_ir, "%):", ir)
    print("(-) INSS (10%):", inss)
    print("FGTS (11%):", fgts)
    print("Total de descontos:", total_desc)
    print("Salário Líquido:", salario_liquido)

main()