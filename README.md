# Refatorador-de-questões

Aplicação em Python, de terminal, que utiliza o Gemini, um LLM do Google (via API REST), para adaptar uma questão de inglês a outra habilidade, mantendo o estilo da questão original.

## Objetivo

Professores de inglês do 6º ao 9º ano às vezes gostam do estilo de uma questão, mas ela não avalia a habilidade que querem trabalhar. O problema surgiu em uma entrevista com uma professora. Este programa retrabalha a questão para a habilidade desejada.

Um LLM é adequado porque a tarefa exige interpretar a questão e a habilidade e escrever um texto novo. Uma regra fixa não faz isso.

## Situação atual

Nível Básico em desenvolvimento. O fluxo foi testado somente com um servidor **simulado**. A chamada **real** ao Gemini ainda não foi feita.

## Como funciona

- **Entrada:** a questão de múltipla escolha, o texto da habilidade (BNCC ou DCRC) e a escolha de simplificar ou não a linguagem.
- **Processamento:** o programa monta um pedido com os critérios de adaptação e o envia ao LLM.
- **Saída:** enunciado, alternativas, gabarito e uma frase que explica como a questão avalia a habilidade.

O professor deve sempre revisar a questão e o gabarito antes de usar.

## Pré-requisitos

- Python 3.10 ou superior
- Git
- Uma chave da API do Gemini, criada no [Google AI Studio](https://aistudio.google.com/apikey)

## Instalação

```
git clone https://github.com/VitorCesarDC/Refatorador-de-quest-es-.git
cd Refatorador-de-quest-es-
python -m venv .venv
```

Ative o ambiente virtual e instale as dependências:

| Sistema | Ativar |
|---|---|
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Linux ou macOS | `source .venv/bin/activate` |

```
pip install -r requirements.txt
```

## Configuração

1. Crie uma chave em [Google AI Studio](https://aistudio.google.com/apikey).
2. Na pasta do projeto, crie um arquivo chamado `.env` com esta linha:

```
GEMINI_API_KEY=sua-chave
```

O `.env` está no `.gitignore` e não vai para o GitHub. Nunca escreva a chave no código.

### LLM utilizado

| Item | Valor |
|---|---|
| Provedor | Google, pela [Gemini API](https://ai.google.dev/gemini-api/docs) |
| Modelo | `gemini-3.8-flash` |
| API | Interactions, recomendada pelo Google para projetos novos |
| Custo | O modelo tem plano gratuito ([preços](https://ai.google.dev/gemini-api/docs/pricing)) |
| Limites | Variam por modelo e projeto. Consulte os seus no [AI Studio](https://aistudio.google.com/rate-limit) |

No plano gratuito, o Google pode usar o conteúdo enviado para melhorar seus produtos. Não inclua dados de alunos nas questões.

O curso oferece um LLM próprio, mas ele só responde dentro de um container do portal, em horário reservado. Isso não combina com a execução local deste projeto.

## Execução

```
python main.py
```

Cole a questão e digite `FIM` em uma linha separada. Faça o mesmo com a habilidade. Depois responda `s` ou `n` para a simplificação.

## Entendendo o código

Tudo está em `main.py`:

| Parte | O que faz |
|---|---|
| `URL` e `MODELO` | Endereço da API e modelo usado. São públicos, por isso podem ficar no código. |
| `INSTRUCOES` | Texto fixo com os critérios de adaptação. Vai em todo pedido, no campo `system_instruction`, que define o comportamento do modelo. |
| `ler_texto` | Lê várias linhas até encontrar `FIM`. Um único `input()` leria só a primeira linha da questão colada. |
| `montar_pedido` | Junta a questão, a habilidade e a opção de linguagem em um texto. Ele vai no campo `input`. |
| `chamar_llm` | Envia um POST em JSON, com a chave no cabeçalho `x-goog-api-key`. `store: False` pede ao Google que não guarde a interação para consulta posterior. `raise_for_status` interrompe o programa se o servidor devolver erro, e `timeout` limita a espera pelo servidor a 120 segundos. No fim, junta o texto das etapas `model_output` da resposta. |
| `main` | Carrega o `.env` com `load_dotenv` e chama as partes em ordem: entrada, pedido, LLM e resultado. |

## Limitações conhecidas

- O modelo pode errar o gabarito ou não avaliar bem a habilidade.
- Uma questão por vez, apenas em texto, sem imagens.
- Os erros ainda aparecem como mensagens técnicas do Python. O tratamento será feito no nível Intermediário.
