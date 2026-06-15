# ============================================================
# AULA 14 — Resgate: A Evolução do Código
# Jovem Programador 2026 | SENAC SC
# ============================================================
#
# Neste arquivo vemos como o InfoStart evoluiu aula a aula.
# O objetivo é mostrar POR QUE precisamos de classes.
#
# ============================================================

print("=" * 50)
print("ETAPA 1 — Variável simples (Aula 9)")
print("=" * 50)
print()

# Um cliente = várias variáveis soltas
# Problema: e se tivermos 100 clientes?
nome   = "Ana Silva"
cpf    = "11111111111"
email  = "ana@email.com"
cidade = "Florianópolis"

print(f"Nome:   {nome}")
print(f"CPF:    {cpf}")
print(f"Email:  {email}")
print(f"Cidade: {cidade}")
print()
print("Problema: e o segundo cliente? Precisaríamos de mais 4 variáveis!")
print("nome2, cpf2, email2, cidade2... e o terceiro? nome3, cpf3...")
print()

print("=" * 50)
print("ETAPA 2 — Lista simples (início da Aula 13)")
print("=" * 50)
print()

# Vários clientes numa lista — mas sem organização
clientes = [
    ["Ana Silva",   "11111111111", "ana@email.com",   "Florianópolis"],
    ["Bruno Costa", "22222222222", "bruno@email.com", "Blumenau"],
]

for c in clientes:
    print(f"Nome: {c[0]} | CPF: {c[1]}")
    # Problema: o que é c[0]? c[1]? Preciso contar...

print()
print("Problema: c[0], c[1]... difícil de lembrar o que cada índice significa!")
print()

print("=" * 50)
print("ETAPA 3 — Lista de dicionários (Aula 13)")
print("=" * 50)
print()

# Melhor — campos com nome
clientes = [
    {"nome": "Ana Silva",   "cpf": "11111111111", "email": "ana@email.com"},
    {"nome": "Bruno Costa", "cpf": "22222222222", "email": "bruno@email.com"},
]

for c in clientes:
    print(f"Nome: {c['nome']} | CPF: {c['cpf']}")

print()
print("Melhorou! Mas ainda não temos comportamentos — só dados.")
print("E se quisermos calcular desconto? Validar CPF? Precisa de função separada.")
print()

print("=" * 50)
print("ETAPA 4 — Classe (Aula 14) ← HOJE!")
print("=" * 50)
print()

# Com classe: dados + comportamentos juntos no mesmo lugar
# Veremos isso nos próximos arquivos!
print("Com uma classe, o cliente sabe:")
print("  ✅ Quais dados tem (atributos: nome, cpf, email)")
print("  ✅ O que sabe fazer (métodos: exibir(), validar())")
print("  ✅ Podemos criar quantos clientes quisermos")
print()
print("Abra o arquivo 02_classe_simples.py para ver como funciona!")

# ============================================================
# RESUMO DA EVOLUÇÃO:
#
# Variável simples   → um dado por vez
# Lista simples      → vários dados, acesso por índice [0][1][2]
# Lista dicionários  → vários dados, acesso por chave ['nome']
# Classe             → dados + comportamentos juntos num objeto
# ============================================================
