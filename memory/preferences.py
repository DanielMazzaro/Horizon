from memory.memory import salvar_memoria, apagar_memoria


PREFERENCIAS_PERMITIDAS = [
    "modo_de_fala",
    "tratamento",
    "idioma",
    "estilo_resposta"
]


def alterar_preferencia(preferencia, valor):
    if preferencia not in PREFERENCIAS_PERMITIDAS:
        return False

    salvar_memoria(preferencia, valor)
    return True


def remover_preferencia(preferencia):
    if preferencia not in PREFERENCIAS_PERMITIDAS:
        return False

    return apagar_memoria(preferencia)