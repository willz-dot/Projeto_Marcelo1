# Com return
def calcular_desconto(preco, percentual):
    desconto = preco * (percentual / 100)
    preco_com_desconto = preco - desconto
    return preco_com_desconto    # DEVOLVE o resultado

preco_final = calcular_desconto(100, 50)
print(f"Preço final com 50% desconto: R${preco_final:.2f}")

#import math
import math
print(math.sqrt(1860))
print(math.pow(2, 10))
print(math.pi)

#from datetime import date
from datetime import date
hoje = date.today()
print(f"Hoje é dia: {hoje}")
print(f"Ano: {hoje.year} | Mês: {hoje.month} | Dia: {hoje.day}")