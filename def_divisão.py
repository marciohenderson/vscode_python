def div ():
    num1 = int(input("Digite um número: "))
    num2 = int(input("Digite outro número: "))
    divisão = num1 / num2
    if num2 == 0:
        print ("Não é possível dividir por zero.")
    else:
        print(f"A divisão de {num1} e {num2} é: {divisão}")
div()
