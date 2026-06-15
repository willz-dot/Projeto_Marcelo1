import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

# ---------------------------
# Configurações iniciais
# ---------------------------

clientes = []
indice_selecionado = None

ADMIN_USUARIO = "admin"
ADMIN_SENHA = "1234"

# ---------------------------
# Funções auxiliares
# ---------------------------

def formatar_nome(texto):
    return " ".join(p.capitalize() for p in texto.strip().split())


def corrigir_maiusculo(entry):
    texto = entry.get()

    if texto.strip() != "":
        texto_corrigido = formatar_nome(texto)

        entry.delete(0, "end")
        entry.insert(0, texto_corrigido)


def formatar_cpf_generico(entry):
    texto = "".join(filter(str.isdigit, entry.get()))[:11]

    novo = ""

    if len(texto) > 0:
        novo += texto[:3]

    if len(texto) > 3:
        novo += "." + texto[3:6]

    if len(texto) > 6:
        novo += "." + texto[6:9]

    if len(texto) > 9:
        novo += "-" + texto[9:11]

    entry.delete(0, "end")
    entry.insert(0, novo)


def formatar_data_generico(entry):
    texto = "".join(filter(str.isdigit, entry.get()))[:8]

    novo = ""

    if len(texto) > 0:
        novo += texto[:2]

    if len(texto) > 2:
        novo += "/" + texto[2:4]

    if len(texto) > 4:
        novo += "/" + texto[4:8]

    entry.delete(0, "end")
    entry.insert(0, novo)


def formatar_telefone(event=None):
    texto = "".join(filter(str.isdigit, entry_telefone.get()))[:11]

    if len(texto) <= 10:

        if len(texto) > 6:
            texto = f"({texto[:2]}) {texto[2:6]}-{texto[6:]}"

        elif len(texto) > 2:
            texto = f"({texto[:2]}) {texto[2:]}"

        elif len(texto) > 0:
            texto = f"({texto}"

    else:

        if len(texto) > 7:
            texto = f"({texto[:2]}) {texto[2:7]}-{texto[7:]}"

        elif len(texto) > 2:
            texto = f"({texto[:2]}) {texto[2:]}"

        elif len(texto) > 0:
            texto = f"({texto}"

    entry_telefone.delete(0, "end")
    entry_telefone.insert(0, texto)


def formatar_cep(event=None):
    texto = "".join(filter(str.isdigit, entry_cep.get()))[:8]

    if len(texto) > 5:
        texto = texto[:5] + "-" + texto[5:]

    entry_cep.delete(0, "end")
    entry_cep.insert(0, texto)


def calcular_idade(data_nascimento):

    try:
        nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")
        hoje = datetime.today()

        idade = hoje.year - nascimento.year

        if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
            idade -= 1

        return idade

    except:
        return None


def limpar_campos():

    for campo in [
        entry_nome,
        entry_cpf,
        entry_data,
        entry_email,
        entry_telefone,
        entry_rua,
        entry_numero,
        entry_bairro,
        entry_cidade,
        entry_estado,
        entry_cep,
        entry_complemento
    ]:
        campo.delete(0, "end")


# ---------------------------
# Navegação entre telas
# ---------------------------

def esconder_frames():
    frame_inicial.pack_forget()
    frame_login_usuario.pack_forget()
    frame_login_admin.pack_forget()
    frame_cadastro.pack_forget()
    frame_admin.pack_forget()
    frame_usuario.pack_forget()


def mostrar_inicial():
    esconder_frames()
    frame_inicial.pack(fill="both", expand=True)


def mostrar_login_usuario():
    esconder_frames()
    frame_login_usuario.pack(fill="both", expand=True)


def mostrar_login_admin():
    esconder_frames()
    frame_login_admin.pack(fill="both", expand=True)


def mostrar_cadastro():
    esconder_frames()
    frame_cadastro.pack(fill="both", expand=True)


def mostrar_admin():
    esconder_frames()
    frame_admin.pack(fill="both", expand=True)
    atualizar_lista()


def mostrar_painel_usuario():
    esconder_frames()
    frame_usuario.pack(fill="both", expand=True)


# ---------------------------
# Cadastro
# ---------------------------

def cadastrar():

    nome = entry_nome.get()
    cpf = entry_cpf.get().replace(".", "").replace("-", "")
    data_nascimento = entry_data.get()
    email = entry_email.get()
    telefone = entry_telefone.get()

    rua = entry_rua.get()
    numero = entry_numero.get()
    bairro = entry_bairro.get()
    cidade = entry_cidade.get()
    estado = entry_estado.get()
    cep = entry_cep.get()
    complemento = entry_complemento.get()

    idade = calcular_idade(data_nascimento)

    campos = [
        nome,
        cpf,
        data_nascimento,
        email,
        telefone,
        rua,
        numero,
        bairro,
        cidade,
        estado,
        cep
    ]

    if any(c.strip() == "" for c in campos):

        label_msg.configure(
            text="Erro: Preencha todos os campos obrigatórios.",
            text_color="red"
        )
        return

    if len(cpf) != 11:

        label_msg.configure(
            text="Erro: CPF inválido.",
            text_color="red"
        )
        return

    if idade is None:

        label_msg.configure(
            text="Erro: Data inválida.",
            text_color="red"
        )
        return

    if idade < 18:

        label_msg.configure(
            text="Erro: Apenas maiores de 18 anos.",
            text_color="red"
        )
        return

    if "@" not in email:

        label_msg.configure(
            text="Erro: E-mail inválido.",
            text_color="red"
        )
        return

    for cliente in clientes:

        if cliente["cpf"] == cpf:

            label_msg.configure(
                text="Erro: CPF já cadastrado.",
                text_color="red"
            )
            return

    clientes.append({"nome": nome, "cpf": cpf, "data_nascimento": data_nascimento, "email": email, "telefone": telefone, "rua": rua, "numero": numero, "bairro": bairro, "cidade": cidade, "estado": estado, "cep": cep, "complemento": complemento})

    label_msg.configure(
        text="Cadastro realizado com sucesso ✅",
        text_color="green"
    )
    
    limpar_campos()
    
# ---------------------------
# Login
# ---------------------------

def login_usuario():

    cpf = entry_login_usuario_cpf.get().replace(".", "").replace("-", "")
    data = entry_login_usuario_data.get()

    for cliente in clientes:

        if cliente["cpf"] == cpf and cliente["data_nascimento"] == data:

            carregar_dados_usuario(cliente)
            mostrar_painel_usuario()
            return

    messagebox.showerror(
        "Erro",
        "CPF ou data de nascimento inválidos."
    )


def login_admin():

    usuario = entry_admin_usuario.get()
    senha = entry_admin_senha.get()

    if usuario == ADMIN_USUARIO and senha == ADMIN_SENHA:
        mostrar_admin()

    else:
        messagebox.showerror(
            "Erro",
            "Login de admin inválido."
        )


# ---------------------------
# CRUD ADMIN
# ---------------------------

def atualizar_lista():

    txt_lista.configure(state="normal")
    txt_lista.delete("1.0", "end")

    if not clientes:

        txt_lista.insert(
            "1.0",
            "Nenhum cadastro encontrado."
        )

    else:

        for i, cliente in enumerate(clientes):

            cpf = cliente["cpf"]

            cpf_formatado = (
                f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}"
            )

            txt_lista.insert(
                "end",
                f"{i} - {cliente['nome']} | CPF: {cpf_formatado}\n"
            )

    txt_lista.configure(state="disabled")


def selecionar_usuario(event=None):

    global indice_selecionado

    try:

        linha = txt_lista.get(
            "insert linestart",
            "insert lineend"
        )

        if "-" not in linha:
            return

        indice = linha.split("-")[0].strip()

        if not indice.isdigit():
            return

        indice = int(indice)

        if indice >= len(clientes):
            return

        cliente = clientes[indice]
        indice_selecionado = indice

        entry_nome.delete(0, "end")
        entry_nome.insert(0, cliente["nome"])

        cpf = cliente["cpf"]

        cpf_formatado = (
            f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}"
        )

        entry_cpf.delete(0, "end")
        entry_cpf.insert(0, cpf_formatado)

        entry_data.delete(0, "end")
        entry_data.insert(0, cliente["data_nascimento"])

        entry_email.delete(0, "end")
        entry_email.insert(0, cliente["email"])

        entry_telefone.delete(0, "end")
        entry_telefone.insert(0, cliente["telefone"])

        entry_rua.delete(0, "end")
        entry_rua.insert(0, cliente["rua"])

        entry_numero.delete(0, "end")
        entry_numero.insert(0, cliente["numero"])

        entry_bairro.delete(0, "end")
        entry_bairro.insert(0, cliente["bairro"])

        entry_cidade.delete(0, "end")
        entry_cidade.insert(0, cliente["cidade"])

        entry_estado.delete(0, "end")
        entry_estado.insert(0, cliente["estado"])

        entry_cep.delete(0, "end")
        entry_cep.insert(0, cliente["cep"])

        entry_complemento.delete(0, "end")
        entry_complemento.insert(0, cliente["complemento"])

        mostrar_cadastro()

    except:
        pass


def editar():

    global indice_selecionado

    if indice_selecionado is None:

        label_msg.configure(
            text="Selecione um usuário primeiro.",
            text_color="red"
        )
        return

    clientes[indice_selecionado] = {

        "nome": entry_nome.get(),
        "cpf": entry_cpf.get().replace(".", "").replace("-", ""),
        "data_nascimento": entry_data.get(),
        "email": entry_email.get(),
        "telefone": entry_telefone.get(),
        "rua": entry_rua.get(),
        "numero": entry_numero.get(),
        "bairro": entry_bairro.get(),
        "cidade": entry_cidade.get(),
        "estado": entry_estado.get(),
        "cep": entry_cep.get(),
        "complemento": entry_complemento.get()
    }

    label_msg.configure(
        text="Cadastro atualizado ✅",
        text_color="green"
    )

    atualizar_lista()
    limpar_campos()


def excluir():

    global indice_selecionado

    if indice_selecionado is None:

        label_msg.configure(
            text="Selecione um usuário primeiro.",
            text_color="red"
        )
        return

    confirmacao = messagebox.askyesno(
        "Confirmação",
        "Deseja excluir este cadastro?"
    )

    if confirmacao:

        clientes.pop(indice_selecionado)

        indice_selecionado = None

        atualizar_lista()
        limpar_campos()


# ---------------------------
# Painel do usuário
# ---------------------------

def carregar_dados_usuario(cliente):

    txt_usuario.configure(state="normal")
    txt_usuario.delete("1.0", "end")

    txt_usuario.insert(
        "end",
        f"Nome: {cliente['nome']}\n"
    )

    txt_usuario.insert(
        "end",
        f"Rua: {cliente['rua']}\n"
    )

    txt_usuario.insert(
        "end",
        f"Bairro: {cliente['bairro']}\n\n"
    )

    txt_usuario.insert(
        "end",
        "INFORMAÇÕES DE COLETA\n"
    )

    txt_usuario.insert(
        "end",
        "-------------------------\n"
    )

    txt_usuario.insert(
        "end",
        "Dias previstos: Terça e Sexta\n"
    )

    txt_usuario.insert(
        "end",
        "Janela estimada: 08h às 14h\n"
    )

    txt_usuario.insert(
        "end",
        "Status: Programado\n"
    )

    txt_usuario.configure(state="disabled")
    # ---------------------------
# Painel do usuário
# ---------------------------

def mostrar_painel_usuario():
    esconder_frames()
    frame_usuario.pack(fill="both", expand=True)

def carregar_dados_usuario(cliente):
    txt_usuario.configure(state="normal")
    txt_usuario.delete("1.0", "end")

    txt_usuario.insert("end", f"Nome: {cliente['nome']}\n")
    txt_usuario.insert("end", f"Rua: {cliente['rua']}\n")
    txt_usuario.insert("end", f"Bairro: {cliente['bairro']}\n\n")

    txt_usuario.insert("end", "INFORMAÇÕES DE COLETA\n")
    txt_usuario.insert("end", "-------------------------\n")
    txt_usuario.insert("end", "Dias previstos: Terça e Sexta\n")
    txt_usuario.insert("end", "Janela estimada: 08h às 14h\n")
    txt_usuario.insert("end", "Status: Programado\n")

    txt_usuario.configure(state="disabled")


frame_usuario = ctk.CTkFrame(app)

ctk.CTkLabel(
    frame_usuario,
    text="RECICLA-ME SE FOR CAPAZ",
    text_color="green",
    font=("Georgia", 22, "bold")
).pack(pady=15)

ctk.CTkLabel(
    frame_usuario,
    text="Área do Usuário",
    font=("Arial", 20, "bold")
).pack(pady=10)

txt_usuario = ctk.CTkTextbox(
    frame_usuario,
    width=700,
    height=400
)
txt_usuario.pack(pady=10)

ctk.CTkButton(
    frame_usuario,
    text="Sair",
    command=mostrar_inicial
).pack(pady=10)

# ---------------------------
# Inicialização
# ---------------------------

mostrar_inicial()

app.mainloop()