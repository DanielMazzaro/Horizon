import json
import urllib.request

from memory.memory import carregar_memoria

MODELO = "qwen3:1.7b"
URL = "http://localhost:11434/api/chat"


def carregar_prompt():

    with open("core/prompt.txt", "r", encoding="utf-8") as arquivo:
        return arquivo.read()


def responder(pergunta):
    prompt = carregar_prompt()
    memoria = carregar_memoria()

    if memoria:
        prompt += "\n\nPREFERÊNCIAS E MEMÓRIAS DO USUÁRIO:\n"

        for chave, valor in memoria.items():
            prompt += f"- {chave}: {valor}"

            
    dados = {
        "model": MODELO,

        "messages": [
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": pergunta
            }
        ],

        "think": False,
        "stream": False
    }

    dados_json = json.dumps(dados).encode("utf-8")

    requisicao = urllib.request.Request(
        URL,
        data=dados_json,
        headers={
            "Content-Type": "application/json"
        }
    )

    try:

        with urllib.request.urlopen(requisicao) as resposta:

            resultado = json.loads(
                resposta.read().decode("utf-8")
            )

            return resultado["message"]["content"]

    except Exception:

        return "Não consegui estabelecer comunicação com meu núcleo de inteligência."

def interpretar_preferencia(pergunta):
    prompt = """
Analise a frase do usuário e determine se ele está pedindo
uma mudança permanente de preferência.

Responda SOMENTE neste formato:

SIM|preferencia|valor

ou:

NAO

Preferências permitidas:
- modo_de_fala
- tratamento
- idioma
- estilo_resposta

IMPORTANTE:
Pedidos para começar, voltar, parar ou deixar de fazer algo
também podem representar uma mudança de preferência.

Exemplos:

Usuário: "Quero que você fale informalmente."
Resposta: SIM|modo_de_fala|informal

Usuário: "A partir de agora fale de forma mais curta."
Resposta: SIM|estilo_resposta|curto

Usuário: "Quero que você fale comigo como Senhor."
Resposta: SIM|tratamento|Senhor

Usuário: "Não quero que você use emojis."
Resposta: SIM|estilo_resposta|sem_emojis

Usuário: "Nunca mais use emojis."
Resposta: SIM|estilo_resposta|sem_emojis

Usuário: "Quero respostas sem emojis."
Resposta: SIM|estilo_resposta|sem_emojis

Usuário: "Quero que você volte a usar emojis."
Resposta: SIM|estilo_resposta|com_emojis

Usuário: "Pode voltar a usar emojis."
Resposta: SIM|estilo_resposta|com_emojis

Usuário: "Agora pode usar emojis novamente."
Resposta: SIM|estilo_resposta|com_emojis

Usuário: "Quero que você seja informal novamente."
Resposta: SIM|modo_de_fala|informal

Usuário: "Volte a falar formalmente."
Resposta: SIM|modo_de_fala|formal

Usuário: "Que horas são?"
Resposta: NAO

Usuário: "Abra a calculadora."
Resposta: NAO
"""

def interpretar_esquecimento(pergunta):
    prompt = """
Analise a frase do usuário e determine se ele está pedindo
para esquecer ou remover permanentemente uma preferência.

Responda SOMENTE neste formato:

SIM|preferencia

ou:

NAO

Preferências permitidas:
- modo_de_fala
- tratamento
- idioma
- estilo_resposta

Exemplos:

Usuário: "Esqueça que eu pedi para você falar informalmente."
Resposta: SIM|modo_de_fala

Usuário: "Pode esquecer minha preferência por respostas curtas."
Resposta: SIM|estilo_resposta

Usuário: "Não quero mais que você use emojis."
Resposta: NAO

Usuário: "Que horas são?"
Resposta: NAO

Usuário: "Abra a calculadora."
Resposta: NAO
"""


    dados = {
        "model": MODELO,
        "messages": [
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": pergunta
            }
        ],
        "think": False,
        "stream": False
    }

    dados_json = json.dumps(dados).encode("utf-8")

    requisicao = urllib.request.Request(
        URL,
        data=dados_json,
        headers={
            "Content-Type": "application/json"
        }
    )

    try:
        with urllib.request.urlopen(requisicao) as resposta:
            resultado = json.loads(
                resposta.read().decode("utf-8")
            )

            return resultado["message"]["content"].strip()

    except Exception:
        return "NAO"