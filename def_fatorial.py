def fatorial():
    num = int(input("Digite um número para saber seu fatorial: "))
    fatorial = 1
    for i in range  (1, num + 1):
        fatorial = fatorial * i
    print(f"O fatorial de {num} é: {fatorial}")
fatorial()