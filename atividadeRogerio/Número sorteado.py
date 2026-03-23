#numero_sorteado

import random


def main():
    jogar()


def jogar():

    numero_secreto = random.randint(1, 100)
    tentativas = 10
    pontos = 100

    print("=== ADIVINHE O NÚMERO ===")
    print("Faixa: 1 a 100")
    print("Você tem 10 tentativas\n")

    while tentativas > 0:

        chute = int(input("Digite seu chute: "))

        if chute == numero_secreto:
            print("Acertou!")
            print("Pontuação:", pontos)
            return

        elif chute < numero_secreto:
            print("O número secreto é MAIOR")

        else:
            print("O número secreto é MENOR")

        tentativas -= 1
        pontos -= 10

        print("Tentativas restantes:", tentativas)
        print()

    print("Fim de jogo!")
    print("Número era:", numero_secreto)
    print("Pontuação:", pontos)


main()
