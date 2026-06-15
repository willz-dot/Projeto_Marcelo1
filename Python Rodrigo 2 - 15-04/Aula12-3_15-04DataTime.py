from datetime import date, datetime
print("++++ Data e Hora ++++")
print()

hoje= date.today()
print(f"Estamos no ano de: {hoje.year}, do mês: {hoje.month} dia: {hoje.day}")

print()

print("*** Calculadora p/ saber o quão velho sou ***")
print()

def calcular_idade(ano, mes, dia):
    hoje = date.today()
    nascimento = date(ano, mes, dia)
    idade = hoje.year - nascimento.year

    if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
        idade -= 1

    return idade

idade = calcular_idade(2002, 12, 25)
print(f"A idade atualmente é: {idade} anos")
print()