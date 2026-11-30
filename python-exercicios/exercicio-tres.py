
def classificar_idade(idade):
    if idade <= 12:
        return "Criança"
    elif idade <= 17:
        return "Adolescente"
    elif idade <= 59:
        return "Adulto"
    else:
        return "Idoso"


idades = []

while True:
    idade = int(input("Digite uma idade (0 para finalizar): "))
    if idade == 0:
        break
    idades.append(idade)

for idade in idades:
    classificacao = classificar_idade(idade)
    print("Idade", idade, ":", classificacao)
