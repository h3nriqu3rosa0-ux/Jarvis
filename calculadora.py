def calculadora_calculos():

    def somar_contas(a, b):
        return a + b


    def multiplicar_contas(a, b):
        return a * b


    def dividir_contas(a, b):
        if b == 0:
            return "Não é possível dividir por zero"
        return a / b


    def subtrair_contas(a, b):
        return a - b


    def potencia(a, b):
        return a ** b


    def resto(a, b):
        return a % b


    while True:

        print("\n--CALCULADORA--")
        print("1 - somar +")
        print("2 - subtrair -")
        print("3 - dividir /")
        print("4 - multiplicar x")
        print("5 - resto da divisão %")
        print("6 - potencia ^")
        print("7 - sair")


        escolha = input("\nescolha qual: ")


        if escolha == "7":
            print("encerrando")
            break


        try:
            num1 = int(input("primeiro numero: "))
            num2 = int(input("segundo numero: "))

        except ValueError:
            print("Digite apenas números!")
            continue



        if escolha == "1":
            calculo = somar_contas(num1, num2)

        elif escolha == "2":
            calculo = subtrair_contas(num1, num2)

        elif escolha == "3":
            calculo = dividir_contas(num1, num2)

        elif escolha == "4":
            calculo = multiplicar_contas(num1, num2)

        elif escolha == "5":
            calculo = resto(num1, num2)

        elif escolha == "6":
            calculo = potencia(num1, num2)

        else:
            print("opção não encontrada")
            continue


        print(f"\nresultado: {calculo}")