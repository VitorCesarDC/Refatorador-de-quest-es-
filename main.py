"""Adapta uma questão de inglês a outra habilidade, usando um LLM."""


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


def main():
    questao = ler_texto("Questão original:")
    habilidade = ler_texto("Habilidade desejada (texto da BNCC ou do DCRC):")
    resposta = input("\nSimplificar a linguagem? (s/n): ")
    simplificar = resposta.strip().lower() == "s"

    print(questao, habilidade, simplificar, sep="\n")


if __name__ == "__main__":
    main()
