import pymysql
conexao = pymysql.connect(
    host='localhost',
    user='root',
    password='root',
    database='teste_aula1marcelo'
)
cursor = conexao.cursor()

def cadastrar():

    nome = input("Digite o seu nome: ")
    telefone = input("Digite o seu telefone: ")
    email = input("Digite o seu email: ")
    cpf = input("Digite o seu CPF: ")
    endereco = input("Digite o seu endereço: ")


    sql = "INSERT INTO cliente (nome, telefone, email, cpf, endereco) VALUES (%s, %s, %s, %s, %s)"
    valores = (nome, telefone, email, cpf, endereco)

    cursor.execute(sql, valores)
    conexao.commit()

    print("Cadastro realizado com sucesso!")
    
def listar():
    print("Lista de clientes:")
    sql = "SELECT * FROM cliente"
    cursor.execute(sql)
    resultados = cursor.fetchall()
    
    for c in resultados:
        print(f"ID: {c[0]}, Nome: {c[1]}, Telefone: {c[2]}, Email: {c[3]}, CPF: {c[4]}, Endereço: {c[5]}", "-" * 30)

def excluir():
    id = input ("Digite o ID que deseja excluir: ")
    sql = "DELETE FROM cliente WHERE id = %s"
    dados = (id,)
    cursor.execute(sql, dados)
    conexao.commit()
    print("Cliente excluído com sucesso!")
    

def atualizar():
    
    id = input("Digite o ID do cliente que deseja atualizar: ")
    novo_nome = input("Digite o novo nome: ")
    novo_telefone = input("Digite o novo telefone: ")
    novo_email = input("Digite o novo email: ")
    novo_cpf = input("Digite o novo CPF: ")
    novo_endereco = input("Digite o novo endereço: ")
    
    sql = "UPDATE cliente SET nome = %s, telefone = %s, email = %s, cpf = %s, endereco = %s WHERE id = %s"
    dados = (novo_nome, novo_telefone, novo_email, novo_cpf, novo_endereco, id)
    cursor.execute(sql, dados) 
    conexao.commit()
    print("Cliente atualizado com sucesso!")
    
    while True:
        print("Escolha uma opção:")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Excluir cliente")
        print("4 - Atualizar cliente")
        print("5 - Sair")

        opcao = input("Digite o número da opção desejada: ")

        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            excluir()
        elif opcao == "4":
            atualizar()
        elif opcao == "5":
            print("Encerrando o programa...")
            break
        
    atualizar()
