import os
from datetime import datetime


# =========================
# AÇÕES DO HORIZON
# =========================

def abrir_calculadora():
    os.system("start calc")
    return "Abrindo a calculadora."


def abrir_bloco_notas():
    os.system("start notepad")
    return "Abrindo o bloco de notas."

def obter_hora():
    hora = datetime.now().strftime("%H:%M")
    return f"Agora são {hora}."


# =========================
# INTENÇÕES
# =========================

INTENCOES = {
    "abrir_calculadora": {
        "palavras": ["calculadora"],
        "comandos": ["abrir", "abra", "abre", "iniciar", "inicia"]
    },

    "abrir_bloco_notas": {
        "palavras": ["bloco de notas"],
        "comandos": ["abrir", "abra", "abre", "iniciar", "inicia"]
    },
    "obter_hora": {
        "palavras": ["hora", "horas"]
    }
}


# =========================
# INTERPRETAÇÃO
# =========================

def interpretar_comando(comando):

    comando = comando.lower().strip()

    # Sair
    if comando in ["sair", "encerrar", "fechar horizon"]:
        return "sair"

    # Verifica as intenções
    for intencao, dados in INTENCOES.items():

        palavras = dados["palavras"]

        if any(palavra in comando for palavra in palavras):

            # Algumas intenções precisam de um verbo
            if "comandos" in dados:

                comandos = dados["comandos"]

                if any(acao in comando for acao in comandos):
                    return intencao

            else:
                return intencao

    return None


# =========================
# EXECUÇÃO
# =========================

ACOES = {
    "abrir_calculadora": abrir_calculadora,
    "abrir_bloco_notas": abrir_bloco_notas,
    "obter_hora": obter_hora
}


def executar_acao(acao):

    if acao == "sair":
        return "SAIR"

    if acao in ACOES:
        return ACOES[acao]()

    return "Ainda não sei fazer isso."