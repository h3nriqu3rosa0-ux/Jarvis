import random


def jogos():

    simbolos = ["pedra", "papel", "tesoura"]

    vitoria = 0
    derrota = 0
    empate = 0


    def status_jogo():
        print(f"vitorias {vitoria}")
        print(f"derrota {derrota}")
        print(f"empate {empate}")


    while True:

        print("\n---------------------")
        print("-pedra|papel|tesoura-")
        print("-------status--------")
        print("--------sair---------")


        eu = input("\nescolha: ")


        if eu == "status":
            status_jogo()
            continue


        elif eu == "sair":
            print("saindo do jogo")
            break


        if eu not in simbolos:
            print("escolhe direito kraio")
            continue


        computador = random.choice(simbolos)
        print(f"\ncomputador escolheu {computador}")


        if eu == "papel" and computador == "pedra":
            print("voce venceu")
            vitoria += 1

        elif eu == "papel" and computador == "tesoura":
            print("computador venceu")
            derrota += 1

        elif eu == "papel" and computador == "papel":
            print("empate")
            empate += 1

        elif eu == "pedra" and computador == "pedra":
            print("empate")
            empate += 1

        elif eu == "pedra" and computador == "tesoura":
            print("voce ganhou")
            vitoria += 1

        elif eu == "pedra" and computador == "papel":
            print("computador ganhou")
            derrota += 1

        elif eu == "tesoura" and computador == "pedra":
            print("computador ganhou")
            derrota += 1

        elif eu == "tesoura" and computador == "tesoura":
            print("empate")
            empate += 1

        elif eu == "tesoura" and computador == "papel":
            print("voce ganhou")
            vitoria += 1