numeros = []

for i in range(5):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

procurar = int(input("Qual número deseja procurar? "))

if procurar in numeros:
    print("O número está na lista!")
else:
    print("O número não está na lista!")
