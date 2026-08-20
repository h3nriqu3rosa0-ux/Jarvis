import datetime
import subprocess
import random
import webbrowser
from bloco import senhas_aleatorias
from calculadora import calculadora_calculos
from Aplicativos import aplicativos_abrir
from Jogopapel import jogos
from sites import definir_sites
from caraoucoroa import caraoucoroajogo



# JARVIS

while True:

    print("\n================")
    print("     ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗")
    print("     ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝")
    print("     ██║███████║██████╔╝██║   ██║██║███████╗")
    print("██   ██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║")
    print("╚█████╔╝██║  ██║██║  ██║ ╚████╔╝ ██║███████║")
    print(" ╚════╝ ╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝")

    print("1 - jogos paralelos")
    print("2 - Hora")
    print("3 - Calculadora")
    print("4 - aplicativos")
    print("5 - criador de senhas")
    print("6 - Sites")
    print("7 - sair")


    comando = input("Digite o comando: ")


    if comando == "1":
        print("1 - Pedra, Papel, Tesoura")
        print("2 - Cara ou Coroa")
        escolher = input("Escolha o joguinho:")
        if escolher == "1":
            jogos()
        elif escolher == "2":
            caraoucoroajogo()


    elif comando == "2":
        agora = datetime.datetime.now()
        print(f"Agora são {agora.hour}:{agora.minute}")


    elif comando == "3":
        calculadora_calculos()


    elif comando == "4":
        aplicativos_abrir()
    

    elif comando == "5":
        senhas_aleatorias()

    elif comando == "6":
        definir_sites()

    elif comando == "7":
        print("Desligando JARVIS...")
        break


    else:
        print("Comando inválido")