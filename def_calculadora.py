def menu():
    print ("Escolha a operação desejada:")
    print ("1 - Soma")
    print ("2 - Subtração")
    print ("3 - Multiplicação")
    print ("4 - Divisão")
def soma (a, b):
    return a + b
def subtração (a, b):
    return a - b
def multiplicação (a, b):
    return a * b
def divisão (a, b):
    if b != 0:
        return a / b
    else:
        return "Erro: Divisão por zero não é permitida."
menu()
opção = int(input("Digite o número da operação desejada: "))
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
if opção == 1:
    resultado = soma(num1, num2)
    print(f"O resultado da soma é: {resultado}")
elif opção == 2:
    resultado = subtração(num1, num2)
    print(f"O resultado da subtração é: {resultado}")
elif opção == 3:
    resultado = multiplicação(num1, num2)
    print(f"O resultado da multiplicação é: {resultado}")
elif opção == 4:
    resultado = divisão(num1, num2)
    print(f"O resultado da divisão é: {resultado}")
else:
    print("Opção inválida. Por favor, escolha uma operação válida.")
