soma = 0
numero = 1
while numero != 0:
    numero = int(input("Digite um número para somar ou 0 para finalizar:  "))
    if numero == 0:
        break
    soma = soma + numero
print(f"A soma de todos os números digitados é: {soma}")