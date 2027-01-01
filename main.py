"""Adapta uma questão de inglês a outra habilidade, usando um LLM."""

import os

import requests

INSTRUCOES = """Você ajuda professores de inglês do 6º ao 9º ano do ensino fundamental.
Você recebe uma questão de múltipla escolha e o texto de uma habilidade curricular.
Reescreva a questão para que ela avalie essa habilidade.

Regras:
- Para acertar, o aluno deve precisar do conhecimento descrito na habilidade.
- Mantenha o estilo da questão original: estrutura, tipo de enunciado e tom.
- Mantenha o mesmo número de alternativas, com uma única correta.
- Use inglês adequado ao ano escolar da habilidade.
- Mantenha o idioma de cada parte da questão original (português ou inglês).

Responda em texto simples, sem Markdown, nesta ordem:
1. Enunciado
2. Alternativas
3. Gabarito
4. Uma frase, em português, explicando como a questão avalia a habilidade"""


def ler_texto(titulo):
    """Lê um texto de várias linhas, até o professor digitar FIM."""
    print(f"\n{titulo}")
    print("(cole o texto e depois digite FIM em uma linha separada)")

    linhas = []
    while True:
        linha = input()
        if linha.strip().upper() == "FIM":
            break
        linhas.append(linha)

    return "\n".join(linhas)


def montar_pedido(questao, habilidade, simplificar):
    """Junta o que o professor informou em um único texto para o LLM."""
    if simplificar:
        linguagem = (
            "Use linguagem mais simples que a da questão original, "
            "sem mudar a habilidade avaliada."
        )
    else:
        linguagem = "Mantenha o nível de linguagem da questão original."

    return (
        f"Questão original:\n{questao}\n\n"
        f"Habilidade desejada:\n{habilidade}\n\n"
        f"Linguagem: {linguagem}"
    )


def chamar_llm(pedido):
    """Envia o pedido ao LLM pela API REST e devolve o texto da resposta."""
    resposta = requests.post(
        os.environ["LLM_URL"],
        headers={"Authorization": f"Bearer {os.environ['LLM_API_KEY']}"},
        json={
            "model": os.environ["LLM_MODEL"],
            "messages": [
                {"role": "system", "content": INSTRUCOES},
                {"role": "user", "content": pedido},
            ],
        },
        timeout=120,
    )
    resposta.raise_for_status()
    return resposta.json()["choices"][0]["message"]["content"]


def main():
    questao = ler_texto("Questão original:")
    habilidade = ler_texto("Habilidade desejada (texto da BNCC ou do DCRC):")
    resposta = input("\nSimplificar a linguagem? (s/n): ")
    simplificar = resposta.strip().lower() == "s"

    pedido = montar_pedido(questao, habilidade, simplificar)

    print("\nAdaptando a questão, aguarde...")
    questao_adaptada = chamar_llm(pedido)

    print("\n=== QUESTÃO ADAPTADA ===\n")
    print(questao_adaptada)


if __name__ == "__main__":
    main()
