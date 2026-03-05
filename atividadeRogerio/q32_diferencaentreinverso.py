#Leia um número inteiro de 3 dígitos e calcule
#a diferença entre o número e o seu inverso
#---------------------------------------------------------
numero = int(input("Digite um número inteiro de 3 dígitos: "))

centena = numero // 100
dezena = (numero % 100) // 10
unidade = numero % 10

inverso = (unidade * 100) + (dezena * 10) + centena

diferenca = numero - inverso

print("Diferença entre o número e seu inverso:", diferenca)