def main():
    hi = int(input("Hora início: "))
    mi = int(input("Minuto início: "))
    hf = int(input("Hora fim: "))
    mf = int(input("Minuto fim: "))

    inicio = hi * 60 + mi
    fim = hf * 60 + mf

    if fim < inicio:
        fim += 24 * 60

    duracao = fim - inicio
    print("Duração:", duracao // 60, "horas e", duracao % 60, "minutos")


main()