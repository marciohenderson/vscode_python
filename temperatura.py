T = float(input("Digite a temperatura em que deseja converter: "))
c = (T - 32) *5/9
f = T * 9/5 + 32
conversor = str(input("Digite a unidade de temperatura que deseja converter: "))
if conversor == "Celsius":
    print (f"✅ A temperatura em Celsius é: {c:.2f}°C")
elif conversor == "Fahrenheit":
    print (f"✅ A temperatura em Fahrenheit é: {f:.2f}°F")
else:
    print ("❌ Esta unidade de temperatura não é válida, tente novamente! ")

