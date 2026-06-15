import pytest
from datetime import datetime

# COPIE as funções abaixo do seu sistema
# ou importe se depois reorganizar o projeto

def formatar_nome(texto):
    return " ".join(p.capitalize() for p in texto.strip().split())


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


# -----------------------
# TESTES
# -----------------------

def test_formatar_nome_simples():
    assert formatar_nome("joao") == "Joao"


def test_formatar_nome_composto():
    assert formatar_nome("joao da silva") == "Joao Da Silva"


def test_formatar_nome_espacos():
    assert formatar_nome("   maria   oliveira   ") == "Maria Oliveira"


def test_calcular_idade_valida():
    idade = calcular_idade("01/01/2000")
    assert idade >= 18


def test_calcular_idade_invalida():
    assert calcular_idade("99/99/9999") is None


def test_calcular_idade_vazia():
    assert calcular_idade("") is None