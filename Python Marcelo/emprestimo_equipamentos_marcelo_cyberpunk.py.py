
# VERSÃO CYBERPUNK VISUAL
import customtkinter as ctk
from tkinter import ttk, messagebox
import pymysql

ctk.set_appearance_mode("dark")

BG_MAIN = "#050816"
BG_SIDEBAR = "#0B1120"
BG_CARD = "#111827"
CYAN = "#00F5FF"
PURPLE = "#A855F7"
TEXT = "#E5E7EB"

DB = {
    "host":"localhost",
    "user":"root",
    "password":"root",
    "database":"controle_emprestimos_equipamentos",
    "charset":"utf8mb4"
}

class Banco:
    @staticmethod
    def conectar():
        return pymysql.connect(**DB)

    @staticmethod
    def login(login, senha):
        con = Banco.conectar()
        cur = con.cursor()
        cur.execute("""
        SELECT u.id_usuario,u.nome,p.nome_perfil,p.id_perfil
        FROM usuarios u
        JOIN perfis p ON p.id_perfil=u.id_perfil
        WHERE u.login=%s AND u.senha=%s
        """,(login,senha))
        r = cur.fetchone()
        con.close()
        return r

class Sistema(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Cyberpunk Control System")
        self.geometry("1400x850")
        self.configure(fg_color=BG_MAIN)

        self.tela_login()

    def limpar(self):
        for w in self.winfo_children():
            w.destroy()

    def criar_card(self,parent,titulo,valor):
        card = ctk.CTkFrame(
            parent,
            fg_color=BG_CARD,
            border_width=2,
            border_color=CYAN,
            corner_radius=15
        )
        card.pack(side="left", padx=15, pady=15, fill="both", expand=True)

        ctk.CTkLabel(
            card,
            text=titulo,
            text_color=CYAN,
            font=("Arial",16,"bold")
        ).pack(pady=(15,5))

        ctk.CTkLabel(
            card,
            text=str(valor),
            font=("Arial",32,"bold"),
            text_color=TEXT
        ).pack(pady=15)

    def tela_login(self):

        self.limpar()

        frame = ctk.CTkFrame(
            self,
            fg_color=BG_CARD,
            border_width=2,
            border_color=CYAN
        )

        frame.place(relx=0.5,rely=0.5,anchor="center")

        ctk.CTkLabel(
            frame,
            text="CYBERPUNK CONTROL",
            text_color=CYAN,
            font=("Arial",28,"bold")
        ).pack(pady=25,padx=40)

        self.ed_login = ctk.CTkEntry(frame,width=300)
        self.ed_login.pack(pady=10)

        self.ed_senha = ctk.CTkEntry(frame,width=300,show="*")
        self.ed_senha.pack(pady=10)

        ctk.CTkButton(
            frame,
            text="ACESSAR",
            fg_color=PURPLE,
            hover_color="#6D28D9",
            command=self.autenticar
        ).pack(pady=20)

    def autenticar(self):

        usuario = Banco.login(
            self.ed_login.get(),
            self.ed_senha.get()
        )

        if not usuario:
            messagebox.showerror("Erro","Login inválido")
            return

        self.usuario = usuario
        self.dashboard()

    def dashboard(self):

        self.limpar()

        self.sidebar = ctk.CTkFrame(
            self,
            width=250,
            fg_color=BG_SIDEBAR,
            corner_radius=0
        )

        self.sidebar.pack(side="left",fill="y")

        self.corpo = ctk.CTkFrame(
            self,
            fg_color=BG_MAIN
        )

        self.corpo.pack(side="right",fill="both",expand=True)

        ctk.CTkLabel(
            self.sidebar,
            text="CYBER\nCONTROL",
            text_color=CYAN,
            font=("Arial",24,"bold")
        ).pack(pady=30)

        ctk.CTkLabel(
            self.sidebar,
            text=f"{self.usuario[1]}\n{self.usuario[2]}",
            text_color=TEXT
        ).pack(pady=15)

        for txt,cmd in [
            ("Dashboard",self.mostrar_dashboard),
            ("Equipamentos",self.abrir_equipamentos),
            ("Usuários",self.abrir_usuarios),
            ("Logout",self.tela_login)
        ]:
            ctk.CTkButton(
                self.sidebar,
                text=txt,
                fg_color="transparent",
                border_width=1,
                border_color=CYAN,
                text_color=CYAN,
                hover_color="#1E293B",
                command=cmd
            ).pack(fill="x",padx=15,pady=6)

        self.mostrar_dashboard()

    def limpar_corpo(self):
        for w in self.corpo.winfo_children():
            w.destroy()

    def mostrar_dashboard(self):

        self.limpar_corpo()

        ctk.CTkLabel(
            self.corpo,
            text="DASHBOARD",
            text_color=CYAN,
            font=("Arial",30,"bold")
        ).pack(pady=20)

        cards = ctk.CTkFrame(self.corpo,fg_color="transparent")
        cards.pack(fill="x")

        total_eq = 0
        total_users = 0

        try:
            con = Banco.conectar()
            cur = con.cursor()

            cur.execute("SELECT COUNT(*) FROM equipamentos")
            total_eq = cur.fetchone()[0]

            cur.execute("SELECT COUNT(*) FROM usuarios")
            total_users = cur.fetchone()[0]

            con.close()
        except:
            pass

        self.criar_card(cards,"Equipamentos",total_eq)
        self.criar_card(cards,"Usuários",total_users)

    def estilizar_tree(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#111827",
            foreground="white",
            fieldbackground="#111827",
            rowheight=30
        )

    def abrir_equipamentos(self):

        self.limpar_corpo()
        self.estilizar_tree()

        titulo = ctk.CTkLabel(
            self.corpo,
            text="EQUIPAMENTOS",
            text_color=CYAN,
            font=("Arial",26,"bold")
        )
        titulo.pack(pady=15)

        tree = ttk.Treeview(
            self.corpo,
            columns=("id","nome","categoria","quantidade"),
            show="headings"
        )

        for c in ("id","nome","categoria","quantidade"):
            tree.heading(c,text=c.upper())

        tree.pack(fill="both",expand=True,padx=20,pady=20)

        try:
            con = Banco.conectar()
            cur = con.cursor()

            cur.execute("""
            SELECT id_equipamento,nome,categoria,quantidade
            FROM equipamentos
            """)

            for r in cur.fetchall():
                tree.insert("", "end", values=r)

            con.close()

        except Exception as e:
            messagebox.showerror("Erro",str(e))

    def abrir_usuarios(self):

        self.limpar_corpo()
        self.estilizar_tree()

        topo = ctk.CTkFrame(self.corpo,fg_color="transparent")
        topo.pack(fill="x",pady=10)

        if self.usuario[2].lower() in ["administrador", "professor"]:

            ctk.CTkButton(
                topo,
                text="Cadastrar Usuário",
                fg_color=PURPLE,
                command=self.cadastrar_usuario
            ).pack(side="left",padx=15)

        tree = ttk.Treeview(
            self.corpo,
            columns=("id","nome","login","perfil"),
            show="headings"
        )

        for c in ("id","nome","login","perfil"):
            tree.heading(c,text=c.upper())

        tree.pack(fill="both",expand=True,padx=20,pady=20)

        con = Banco.conectar()
        cur = con.cursor()

        cur.execute("""
        SELECT u.id_usuario,u.nome,u.login,p.nome_perfil
        FROM usuarios u
        JOIN perfis p ON p.id_perfil=u.id_perfil
        """)

        for r in cur.fetchall():
            tree.insert("", "end", values=r)

        con.close()

    def cadastrar_usuario(self):

        if self.usuario[2].lower() == "assistente":
            messagebox.showerror(
                "Acesso Negado",
                "Você não possui permissão para cadastrar usuários."
            )
            return

        janela = ctk.CTkToplevel(self)
        janela.geometry("450x450")
        janela.configure(fg_color=BG_MAIN)

        nome = ctk.CTkEntry(janela,placeholder_text="Nome",width=300)
        nome.pack(pady=15)

        login = ctk.CTkEntry(janela,placeholder_text="Login",width=300)
        login.pack(pady=15)

        senha = ctk.CTkEntry(janela,placeholder_text="Senha",width=300)
        senha.pack(pady=15)

        perfis = (
            ["professor","assistente"]
            if self.usuario[2].lower()=="professor"
            else ["administrador","professor","assistente"]
        )

        perfil = ctk.CTkComboBox(janela,values=perfis,width=300)
        perfil.pack(pady=15)

        def salvar():
            con = Banco.conectar()
            cur = con.cursor()

            cur.execute(
                "SELECT id_perfil FROM perfis WHERE nome_perfil=%s",
                (perfil.get(),)
            )

            p = cur.fetchone()

            cur.execute("""
            INSERT INTO usuarios
            (nome,login,senha,id_perfil)
            VALUES (%s,%s,%s,%s)
            """,(nome.get(),login.get(),senha.get(),p[0]))

            con.commit()
            con.close()

            messagebox.showinfo("Sucesso","Usuário cadastrado")
            janela.destroy()

        ctk.CTkButton(
            janela,
            text="SALVAR",
            fg_color=PURPLE,
            command=salvar
        ).pack(pady=20)

if __name__ == "__main__":
    Sistema().mainloop()