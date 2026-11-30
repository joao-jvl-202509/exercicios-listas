numeros = [15, 8, 32, 4, 21]

maior = numeros[0]

for numero in numeros:
    if numero > maior:
        maior = numero

print("O maior número é:", maior)
