# 1 parâmetro
def saudar_cliente(nome):
    print(f'Olá, {nome}! Bem-vindo ao InfoStart.')


saudar_cliente('Ana')
saudar_cliente('Bruno')

# 2 parâmetros
def exibir_cliente(nome, cidade):
    print(f'Cliente: {nome} — Cidade: {cidade}')


exibir_cliente('Ana', 'Florianópolis')
exibir_cliente('Bruno', 'Blumenau')

# Parâmetro com valor padrão
def exibir_status(nome, status='Ativo'):
    print(f'{nome}: {status}')


exibir_status('Ana')                 # usa 'Ativo' automaticamente
exibir_status('Bruno', 'Inativo')    # sobrescreve o padrão