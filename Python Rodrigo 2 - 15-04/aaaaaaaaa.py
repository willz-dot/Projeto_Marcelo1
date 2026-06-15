nomes = ["Cleberto", "Joarez", "Anastacio", "Mario"]
#            0          1           2          3
print(nomes[0])  # Cleberto - primeiro elemento
print(nomes[-1])  # Mario - último elemento
print(len(nomes)) # 4 - quantidade de elementos na lista

#############################################################

clientes = ["Joarez", "Anastacio", "Mario"]

clientes.append("Cleberto")
clientes.remove("Joarez")
clientes.sort()
for nome in clientes:
    print(f"Cliente: {nome}")