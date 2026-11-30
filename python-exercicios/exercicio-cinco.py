notas = []

while True:
    nota = float(input("Digite uma nota (negativa para finalizar): "))
    if nota < 0:
        break

    notas.append(nota)

if len(notas) > 0:
    soma = 0
    for nota in notas:
        soma += nota
    media = soma / len(notas)

    print("Soma total:", soma)
    print("Média das notas:", media)

else:
    print("Nenhuma nota foi informada!")
