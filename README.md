# langchain-course

Projeto de estudos de LangChain com Python e `uv`.

## Pré-requisitos

- [uv](https://docs.astral.sh/uv/) instalado
- Python 3.14 (o `uv` usa a versão em `.python-version`)

## Configuração

1. Instale as dependências:

```bash
uv sync
```

2. Copie o arquivo de exemplo e preencha a chave da OpenAI:

```bash
cp .env.example .env
```

Abra o `.env` e substitua `your-openai-api-key-here` pela sua chave. Não compartilhe esse arquivo.

## Como executar

```bash
uv run python main.py
```

## Ferramentas de desenvolvimento

`black` e `isort` ficam no grupo `dev` (parecido com `scope test` no Maven). Eles são instalados com `uv sync` e não fazem parte das dependências de execução do projeto.

```bash
uv run black .
uv run isort .
```
