import pymysql

# ==========================
# conexão mysql
# ==========================

conexao = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="controle_emprestimos_equipamentos",
    charset="utf8mb4"
)

cursor = conexao.cursor()

# ==========================
# login
# ==========================

print("=" * 40)
print("sistema de controle de acesso")
print("=" * 40)

login = input("login: ")
senha = input("senha: ")

sql_usuario = """
select * from usuarios
where login = %s
and senha = %s
"""

cursor.execute(sql_usuario, (login, senha))
usuario = cursor.fetchone()

if not usuario:
    print("\nlogin ou senha inválidos")
    conexao.close()
    exit()

# ajuste caso a ordem das colunas seja diferente
id_usuario = usuario[0]
nome = usuario[1]
id_perfil = usuario[4]

# ==========================
# buscar perfil
# ==========================

sql_perfil = """
select * from perfis
where id_perfil = %s
"""

cursor.execute(sql_perfil, (id_perfil,))
perfil = cursor.fetchone()
nome_perfil = perfil[1]

print("\nlogin realizado com sucesso")
print(f"usuário: {nome}")
print(f"perfil: {nome_perfil}")

# ==========================
# buscar permissões do perfil
# ==========================

sql_relacoes = """
select * from perfil_permissao
where id_perfil = %s
"""

cursor.execute(sql_relacoes, (id_perfil,))
relacoes = cursor.fetchall()
permissoes = []

print("\npermissões encontradas:")

for relacao in relacoes:
    id_permissao = relacao[1]

    sql_permissao = """
    select * from permissoes
    where id_permissao = %s
    """

    cursor.execute(sql_permissao, (id_permissao,))
    permissao = cursor.fetchone()
    nome_permissao = permissao[1]
    permissoes.append(nome_permissao)
    print(f"- {nome_permissao}")

# ==========================
# teste das permissões
# ==========================

print("\n" + "=" * 40)
print("teste das permissões")
print("=" * 40)

if "consultar" in permissoes:
    print("consultar -> permitido")
else:
    print("consultar -> negado")

if "cadastrar" in permissoes:
    print("cadastrar -> permitido")
else:
    print("cadastrar -> negado")

if "editar" in permissoes:
    print("editar -> permitido")
else:
    print("editar -> negado")

if "excluir" in permissoes:
    print("excluir -> permitido")
else:
    print("excluir -> negado")

# ==========================
# menu conforme permissões
# ==========================

print("\n" + "=" * 40)
print("menu disponível")
print("=" * 40)

if "consultar" in permissoes:
    print("1 - consultar equipamentos")

if "cadastrar" in permissoes:
    print("2 - cadastrar equipamento")

if "editar" in permissoes:
    print("3 - editar equipamento")

if "excluir" in permissoes:
    print("4 - excluir equipamento")

# ==========================
# consulta equipamentos
# ==========================

if "consultar" in permissoes:

    opcao = input("\ndeseja listar os equipamentos? (s/n): ")
    if opcao.lower() == "s":

        try:

            cursor.execute("select * from equipamentos")
            equipamentos = cursor.fetchall()

            print("\n" + "=" * 80)
            print("equipamentos cadastrados")
            print("=" * 80)

            for equipamento in equipamentos:
                print(equipamento)

        except Exception as erro:
            print(f"\nerro ao consultar equipamentos: {erro}")

# ==========================
# encerramento
# ==========================

conexao.close()

print("\nconexão encerrada.")