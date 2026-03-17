soma = int(input("Quantos números você quer somar? "))
contador = 0
soma_total = 0
while contador < soma:
    numero = int(input("digite um número para somar: "))
    soma_total = soma_total + numero
    contador = contador + 1
print(f"A soma de todos os números digitados é: {soma_total}")