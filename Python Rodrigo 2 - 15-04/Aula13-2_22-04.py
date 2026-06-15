clientes = [
    {"Nome": "Cleberto", "CPF": "123.456.789-01", "Cidade": "Banhópolis"},
    {"Nome": "Joarez", "CPF": "987.654.321-00", "Cidade": "Centrópolis"},
    {"Nome": "Anastacio", "CPF": "111.222.333-44", "Cidade": "Pantonalto"},
    {"Nome": "Mario", "CPF": "555.666.777-88", "Cidade": "Lagoania"},
    {"Nome": "Clarice", "CPF": "999.888.777-66", "Cidade": "Serenópolis"},
    {"Nome": "Matsunaga", "CPF": "444.333.222-11", "Cidade": "Florânia"},
    {"Nome": "Mariana", "CPF": "222.333.444-55", "Cidade": "Montelândia"},
]

# Listando clientes
for cliente in clientes:
    print(f"Cliente: {cliente['Nome']}, CPF: {cliente['CPF']}, Cidade: {cliente['Cidade']}")

# Buscando cliente por nome
def buscar_cliente(nome):
    for cliente in clientes:
        if cliente["Nome"] == nome:
            return cliente
    return None

resultado = buscar_cliente("Mario")
if resultado:
    print(f"Encontrado: {resultado['Nome']}, CPF: {resultado['CPF']}, Cidade: {resultado['Cidade']}")