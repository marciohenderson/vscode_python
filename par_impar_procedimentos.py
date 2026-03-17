num = int(input("Digite um número para saber se ele é par ou ímpar: "))
def par_impar(num):
    if num % 2 == 0:
        return "par!"
    else:
        return "ímpar!"
resultado = par_impar(num)
print(f"O número {num} é: {resultado}")