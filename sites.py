import webbrowser


def definir_sites():
    print("---Sites---")
    print("1 - Youtube")
    print("2 - GitHub")
    print("3 - Arena Ai")
    print("4 - Instagram")
    print("5 - Gmail")

    escolhas = input("qual site voce quer acessar:")

    if escolhas == "1":
        webbrowser.open("https://youtube.com")

    elif  escolhas == "2":
        webbrowser.open("https://github.com/torvalds")

    elif escolhas == "3":
        webbrowser.open("https://arena.ai/")

    elif escolhas == "4":
        webbrowser.open("https://www.instagram.com/")

    elif escolhas == "5":
        webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
