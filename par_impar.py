numero = int(input("Digite qualquer número aqui: "))
if numero % 2 == 0:
    print("Este número é par! por que o resto da divisão é 0")
else:
    print(f"Este número é impar! por que o resto da divisão é {numero % 2} e não 0")