numeros = []

while True:
    numero = int(input("Digite um número (0 para finalizar): "))
    if numero == 0:
        break
    numeros.append(numero)

soma = 0

for numero in numeros:
    soma += numero

print("A soma total é:", soma)
