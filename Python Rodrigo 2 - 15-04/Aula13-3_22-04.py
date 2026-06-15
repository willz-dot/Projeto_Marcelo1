import customtkinter as ctk

# Dados

clientes = []

# Funções

def cadastrar():
    nome = entry_nome.get()
    cpf = entry_cpf.get()

    # Verificar campos em branco
    if nome.strip() == "" or cpf.strip() == "":
        label_msg.configure(text="Erro: Nenhum campo pode ficar em branco.",text_color="red")
        return

    # Verificar se CPF contém apenas números
    if not cpf.isdigit():
        label_msg.configure(text="Erro: O CPF deve conter apenas números.",text_color="red")
        return

    # Verificar se CPF tem exatamente 11 dígitos
    if len(cpf) != 11:
        label_msg.configure(text="Erro: O CPF deve ter exatamente 11 dígitos.",text_color="red")
        return

    # Cadastro válido
    clientes.append({"nome": nome,"cpf": cpf})

    label_msg.configure(
        text="Cadastro realizado com sucesso ✅", text_color="green")

    limpar_campos()
    atualizar_lista()

def limpar_campos():
    entry_nome.delete(0, "end")
    entry_cpf.delete(0, "end")

def atualizar_lista():
    txt_lista.configure(state="normal")
    txt_lista.delete("1.0", "end")

    if not clientes:
        txt_lista.insert("1.0", "Nenhum cliente cadastrado ainda.")
    else:
        for i, cliente in enumerate(clientes, start=1):
            txt_lista.insert("end", f"{i}. Nome: {cliente['nome']} | CPF: {cliente['cpf']}\n")

    txt_lista.configure(state="disabled")

def buscar():
    cpf_busca = entry_busca.get()

    if cpf_busca.strip() == "":
        label_msg_busca.configure(text="Digite um CPF para buscar.", text_color="red")
        return

    for cliente in clientes:
        if cliente["cpf"] == cpf_busca:
            label_msg_busca.configure(text=f"Cliente encontrado:\nNome: {cliente['nome']}\nCPF: {cliente['cpf']}",text_color="green")
            return

    label_msg_busca.configure(
        text="CPF não encontrado.",
        text_color="red")

# Janela principal

app = ctk.CTk()
app.title("Aula 13 - Testando CTk - 22/04/2026")
app.geometry("820x480")
app.resizable(False, False)

# Títulos

ctk.CTkLabel(
    app,
    text="Olá, seja bem-vindo(a) ao RECICLA-ME SE FOR CAPAZ!", font=("Arial", 24)).pack(pady=(20, 2))

ctk.CTkLabel(app, text="Cadastro de Usuário",font=("Arial", 18)).pack(pady=(0, 10))

# Abas

tabview = ctk.CTkTabview(app, height=420)
tabview.pack(fill="x", padx=20, pady=10)

aba_cadastro = tabview.add("Cadastro")
aba_lista = tabview.add("Listar")
aba_busca = tabview.add("Busca")

# ABA CADASTRO

ctk.CTkLabel(aba_cadastro, text="Nome completo", anchor="w").pack(fill="x", padx=10)
entry_nome = ctk.CTkEntry(aba_cadastro, placeholder_text="Ex: João Silva")
entry_nome.pack(fill="x", padx=10, pady=(2, 8))

ctk.CTkLabel(aba_cadastro, text="CPF (apenas números)", anchor="w").pack(fill="x", padx=10)
entry_cpf = ctk.CTkEntry(aba_cadastro, placeholder_text="Ex: 12345678900")
entry_cpf.pack(fill="x", padx=10, pady=(2, 8))

frame_btn = ctk.CTkFrame(aba_cadastro, fg_color="transparent")
frame_btn.pack(fill="x", padx=10)

ctk.CTkButton(frame_btn,text="Cadastrar",height=40,font=("Arial", 13, "bold"),command=cadastrar).pack(side="left", expand=True, fill="x", padx=(0, 5))

ctk.CTkButton(frame_btn,text="Limpar", height=40,fg_color="gray30",hover_color="gray40",command=limpar_campos).pack(side="left", expand=True, fill="x", padx=(5, 0))

label_msg = ctk.CTkLabel(aba_cadastro,text="", font=("Arial", 13),anchor="w", wraplength=600)
label_msg.pack(fill="x", padx=10, pady=10)

# ABA LISTAR

txt_lista = ctk.CTkTextbox(aba_lista,height=240,font=("Courier New", 13))
txt_lista.pack(fill="x", padx=10, pady=10)
txt_lista.insert("1.0", "Nenhum cliente cadastrado ainda.")
txt_lista.configure(state="disabled")

ctk.CTkButton(aba_lista, text="Atualizar Lista", height=36,command=atualizar_lista).pack(fill="x", padx=10, pady=(0, 10))

# ABA BUSCA

ctk.CTkLabel( aba_busca,text="Digite o CPF para buscar:",anchor="w").pack(fill="x", padx=10, pady=(20, 4))

entry_busca = ctk.CTkEntry(aba_busca,placeholder_text="Ex: 12345678900", height=36)
entry_busca.pack(fill="x", padx=10, pady=(0, 10))

ctk.CTkButton(aba_busca, text="Buscar", height=40,font=("Arial", 13, "bold"),command=buscar).pack(fill="x", padx=10)

label_msg_busca = ctk.CTkLabel(aba_busca, text="", font=("Arial", 13), anchor="w", wraplength=600)
label_msg_busca.pack(fill="x", padx=10, pady=10)

# Rodapé

ctk.CTkLabel(app,text="Sistema InfoStart · Jovem Programador 2026 · SENAC SC",text_color="gray",font=("Arial", 11)).pack(side="bottom", pady=10)

# Loop principal

app.mainloop()