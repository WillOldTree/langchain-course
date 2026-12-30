# langchain-course

Projeto de estudos de LangChain com Python, `uv` e Google Gemini (plano gratuito).

## Pré-requisitos

- [uv](https://docs.astral.sh/uv/) instalado
- Python 3.14 (o `uv` usa a versão em `.python-version`)
- Conta Google para criar a chave no [Google AI Studio](https://aistudio.google.com/apikey)

## Configuração

1. Instale as dependências:

```bash
uv sync
```

2. Crie uma chave em [Google AI Studio](https://aistudio.google.com/apikey).

3. Copie o arquivo de exemplo:

```bash
cp .env.example .env
```

4. Abra o `.env` e substitua `your-google-api-key-here` pelo valor de `GOOGLE_API_KEY`. Não compartilhe esse arquivo.

## Como executar

```bash
uv run python main.py
```

O programa lê `GOOGLE_API_KEY` do `.env` e chama o modelo `gemini-helium`, que a documentação oficial lista como gratuito no Free Tier.

## Documentação oficial

- [ChatGoogleGenerativeAI (LangChain)](https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai)
- [Modelos Gemini](https://ai.google.dev/gemini-api/docs/models)
- [Escolher um modelo](https://aistudio.google.com/docs/choosing-a-model)
- [Preços e Free Tier](https://ai.google.dev/gemini-api/docs/pricing)
- [Chave de API](https://aistudio.google.com/docs/api-key)
- [Gemini Helium](https://aistudio.google.com/docs/models/gemini-helium)

## Ferramentas de desenvolvimento

`black` e `isort` ficam no grupo `dev` (parecido com `scope test` no Maven). Eles são instalados com `uv sync` e não fazem parte das dependências de execução do projeto.

```bash
uv run black .
uv run isort .
```
