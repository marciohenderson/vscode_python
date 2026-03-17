num1 = float(input("Digite seu primeiro número aqui: "))
num2 = float(input("Digite seu segundo número aqui: "))
operação = str(input("Digite a operação que deseja realizar: "))
if operação == "adição":
    resultador = num1 + num2
elif operação == "subtração":
    resultador = num1 - num2
elif operação == "multiplicação":
    resultador = num1 * num2
elif operação == "divisão":
    if num2 == 0:
        print ("Essa operação não é possível.. ❌ ")
    resultador = None
else:
    resultador = num1 / num2
if resultador is not None:
    print (f"✅ Este é o resultado: {resultador}")