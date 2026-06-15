class Cliente:
    def __init__(self, nome, cpf, email):
        self.nome = nome
        self.cpf = cpf
        self.email = email

    def exibir(self):
        print(f'Nome: {self.nome}')
        print(f'CPF: {self.cpf}')
        print(f'Email: {self.email}')

    def atualizar_email(self, novo_email):
        self.email = novo_email
        print(f'Email atualizado para: {self.email}')

    def validar_email(self):
        return '@' in self.email

    def __str__(self):
        return f'Cliente({self.nome})'


# Código principal (fora da classe)
c = Cliente('Ana Silva', '11111111111', 'anaengomadinhajunior@gmail.com')
c.exibir()
c.atualizar_email("novinhoemfolha@gmail.com")
print(c.validar_email())
print(c)