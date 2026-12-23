import json
import os

ARQUIVO_MEMORIA = "memory/memoria.json"


def carregar_memoria():
    if os.path.exists(ARQUIVO_MEMORIA):
        with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    return {}


def salvar_memoria(chave, valor):
    memoria = carregar_memoria()

    memoria[chave] = valor

    with open(ARQUIVO_MEMORIA, "w", encoding="utf-8") as arquivo:
        json.dump(memoria, arquivo, ensure_ascii=False, indent=4)


def consultar_memoria(chave):
    memoria = carregar_memoria()

    return memoria.get(chave)


def apagar_memoria(chave):
    memoria = carregar_memoria()

    if chave in memoria:
        del memoria[chave]

        with open(ARQUIVO_MEMORIA, "w", encoding="utf-8") as arquivo:
            json.dump(memoria, arquivo, ensure_ascii=False, indent=4)

        return True

    return False