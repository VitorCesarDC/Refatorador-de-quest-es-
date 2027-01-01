# Refatorador-de-questões

Aplicação em Python, de terminal, que utiliza um LLM (via API REST) para adaptar uma questão de inglês a outra habilidade, mantendo o estilo da questão original.

## Objetivo

Professores de inglês do 6º ao 9º ano às vezes gostam do estilo de uma questão, mas ela não avalia a habilidade que querem trabalhar. O problema surgiu em uma entrevista com uma professora. Este programa retrabalha a questão para a habilidade desejada.

Um LLM é adequado porque a tarefa exige interpretar a questão e a habilidade e escrever um texto novo. Uma regra fixa não faz isso.

## Situação atual

Nível Básico em desenvolvimento. O fluxo foi testado somente com um servidor **simulado**. A chamada **real** ao LLM ainda não foi feita.

## Como funciona

- **Entrada:** a questão de múltipla escolha, o texto da habilidade (BNCC ou DCRC) e a escolha de simplificar ou não a linguagem.
- **Processamento:** o programa monta um pedido com os critérios de adaptação e o envia ao LLM.
- **Saída:** enunciado, alternativas, gabarito e uma frase que explica como a questão avalia a habilidade.

O professor deve sempre revisar a questão e o gabarito antes de usar.

## Pré-requisitos

- Python 3.10 ou superior
- Git
- Acesso a um LLM cuja API siga o formato *chat completions*

## Instalação

```
git clone https://github.com/VitorCesarDC/Refatorador-de-quest-es-.git
cd Refatorador-de-quest-es-
python -m venv .venv
```

Ative o ambiente virtual e instale a dependência:

| Sistema | Ativar |
|---|---|
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Linux ou macOS | `source .venv/bin/activate` |

```
pip install -r requirements.txt
```

## Configuração

O programa lê três variáveis de ambiente. Nunca escreva a chave no código.

| Variável | Conteúdo |
|---|---|
| `LLM_URL` | Endereço completo que recebe o pedido |
| `LLM_MODEL` | Nome do modelo |
| `LLM_API_KEY` | Sua chave de acesso |

Windows (PowerShell):

```powershell
$env:LLM_URL = "endereço"
$env:LLM_MODEL = "modelo"
$env:LLM_API_KEY = "chave"
```

Linux ou macOS:

```bash
export LLM_URL="endereço"
export LLM_MODEL="modelo"
export LLM_API_KEY="chave"
```

Elas valem apenas para o terminal aberto.

## Execução

```
python main.py
```

Cole a questão e digite `FIM` em uma linha separada. Faça o mesmo com a habilidade. Depois responda `s` ou `n` para a simplificação.

## Entendendo o código

Tudo está em `main.py`:

| Parte | O que faz |
|---|---|
| `INSTRUCOES` | Texto fixo com os critérios de adaptação. Vai em todo pedido, como mensagem `system`, que define o comportamento do modelo. |
| `ler_texto` | Lê várias linhas até encontrar `FIM`. Um único `input()` leria só a primeira linha da questão colada. |
| `montar_pedido` | Junta a questão, a habilidade e a opção de linguagem em um texto. Ele vai como mensagem `user`. |
| `chamar_llm` | Lê a configuração com `os.environ`, envia um POST em JSON com a chave no cabeçalho `Authorization` e extrai o texto da resposta. `raise_for_status` interrompe o programa se o servidor devolver erro, e `timeout` limita a espera pelo servidor a 120 segundos. |
| `main` | Chama as partes em ordem: entrada, pedido, LLM e resultado. |

## Limitações conhecidas

- O modelo pode errar o gabarito ou não avaliar bem a habilidade.
- Uma questão por vez, apenas em texto, sem imagens.
- Os erros ainda aparecem como mensagens técnicas do Python. O tratamento será feito no nível Intermediário.
