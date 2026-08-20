import subprocess

def aplicativos_abrir():

    print("1 - brave")
    print("2 - spotify")
    print("3 - vscodium")
    print("4 - arquivos")

    escolha = input("escolha: ")

    if escolha == "1":
        subprocess.Popen(["brave"])

    elif escolha == "2":
        subprocess.Popen(["spotify"])

    elif escolha == "3":
        subprocess.Popen(["vscodium"])

    elif escolha == "4":
        subprocess.Popen(["dolphin"])