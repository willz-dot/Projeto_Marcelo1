def verificar_idade():
    idade_texto = input("Digite sua idade: ")

    if not idade_texto.isdigit():
        print("Digite apenas números.")
        return

    idade = int(idade_texto)

    if idade < 18:
        print("Menor de idade. Acesso não permitido.")
    else:
        print("Maior de idade. Acesso permitido.")

verificar_idade()
