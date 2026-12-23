import time
from commands.system import interpretar_comando, executar_acao
from memory.memory import salvar_memoria, consultar_memoria
from core.ai import responder, interpretar_preferencia, interpretar_esquecimento
from memory.preferences import alterar_preferencia, remover_preferencia

print("HORIZON: Olá! Estou pronto para ajudar.")


while True:

    comando = input("Você: ").lower().strip()

       # =========================
    # ESQUECIMENTO DE MEMÓRIA
    # =========================

    palavras_esquecimento = [
        "esqueça",
        "esqueca",
        "esquecer",
        "remova",
        "remover",
        "apague",
        "apagar"
    ]

    if any(palavra in comando for palavra in palavras_esquecimento):

        resultado_esquecimento = interpretar_esquecimento(comando)

        if resultado_esquecimento.startswith("SIM|"):

            partes = resultado_esquecimento.split("|")

            if len(partes) == 2:

                preferencia = partes[1]

                print(
                    f"HORIZON: Entendi. Deseja que eu remova permanentemente "
                    f"a preferência '{preferencia}' da minha memória?"
                )

                confirmacao = input("Você: ").lower().strip()

                if confirmacao in ["sim", "s", "sim, pode", "pode", "claro"]:

                    if remover_preferencia(preferencia):
                        print(
                            "HORIZON: A preferência foi removida da minha memória."
                        )
                    else:
                        print(
                            "HORIZON: Não encontrei essa preferência na minha memória."
                        )

                else:

                    print(
                        "HORIZON: Entendido. A preferência permanecerá armazenada."
                    )

                continue
            
        resultado_preferencia = interpretar_preferencia(comando)
        

        if resultado_preferencia.startswith("SIM|"):
            partes = resultado_preferencia.split("|")

            if len(partes) == 3:
                preferencia = partes[1]
                valor = partes[2]

                print(
                    f"HORIZON: Entendi. Deseja que eu memorize permanentemente "
                    f"que sua preferência para '{preferencia}' é '{valor}'?"
                )

                confirmacao = input("Você: ").lower().strip()

                if confirmacao in ["sim", "s", "sim, pode", "pode", "claro"]:
                    if alterar_preferencia(preferencia, valor):
                        print(
                            "HORIZON: Preferência registrada e armazenada permanentemente."
                        )
                    else:
                        print(
                            "HORIZON: Não foi possível armazenar essa preferência."
                        )

                else:
                    print(
                        "HORIZON: Entendido. A preferência não será armazenada."
                    )

                continue


    # =========================
    # MEMÓRIA
    # =========================

    if comando.startswith("meu nome é "):

        nome = comando.replace("meu nome é ", "").strip()

        salvar_memoria("nome", nome)

        print(f"HORIZON: Prazer, {nome}!")
        continue


    if comando in [
        "qual é meu nome",
        "qual meu nome",
        "você sabe meu nome"
    ]:

        nome = consultar_memoria("nome")

        if nome:
            print(f"HORIZON: Seu nome é {nome}.")
        else:
            print("HORIZON: Ainda não sei seu nome.")

        continue


    # =========================
    # COMANDOS DO SISTEMA
    # =========================

    acao = interpretar_comando(comando)

    if acao is not None:

        resposta = executar_acao(acao)

        if resposta == "SAIR":
            print("HORIZON: Até mais!")
            break

        print(f"HORIZON: {resposta}")
        continue


    # =========================
    # INTELIGÊNCIA ARTIFICIAL
    # =========================

    inicio = time.perf_counter()

    resposta = responder(comando)

    fim = time.perf_counter()

    print(f"[DEBUG] responder: {fim - inicio:.2f}s")

    print(f"HORIZON: {resposta}")