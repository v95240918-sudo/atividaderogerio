# Leia duas notas e calcule a média
# Informe se o aluno está aprovado (média >= 7)
# ---------------------------------------------------------
nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))

media = (nota_1 + nota_2) / 2

if media >= 7:
        print("Aluno aprovado")
else:
        print("Aluno reprovado")