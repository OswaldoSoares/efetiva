# `chamar_telegram`

Chama um método da API do Telegram com o token do `.env`.

## Fluxo de Execução

1. Lê `TELEGRAM_BOT_TOKEN`; vazio, gera `TelegramErro`.
2. Faz o POST com limite de tempo.
3. Devolve o `result` quando o Telegram aceita.
4. Na recusa ou falha de rede, registra no log (sem o token) e gera `TelegramErro`.

## Parâmetros

- `metodo` (`str`): Método da API, como `sendMessage`.
- `dados` (`dict`): Campos do envio.
- `arquivos` (`dict`): Arquivos do envio.

## Retorno

- `result` da resposta do Telegram.

## Dependências

- Nenhuma função documentada.

## Código da Função

```{py3 linenums="1"}
def chamar_telegram(metodo, dados=None, arquivos=None):
    token = settings.TELEGRAM_BOT_TOKEN
    if not token:
        raise TelegramErro("Token do Telegram não configurado.")
    try:
        resposta = requests.post(
            URL_API.format(token, metodo),
            data=dados,
            files=arquivos,
            timeout=(5, 30),
        ).json()
    except (requests.RequestException, ValueError) as erro:
        # O texto do erro contém a URL com o token: registra só o tipo.
        logger.error("Telegram %s: %s", metodo, type(erro).__name__)
        raise TelegramErro("Sem resposta do Telegram.") from None
    if resposta.get("ok"):
        return resposta["result"]
    descricao = resposta.get("description", "")
    logger.error(
        "Telegram %s: %s %s", metodo, descricao, resposta.get("parameters", "")
    )
    for trecho, mensagem in MENSAGENS_ERRO:
        if trecho in descricao.lower():
            raise TelegramErro(mensagem)
    raise TelegramErro("O Telegram recusou o envio.")
```

## Exemplo de Uso

```{py3 linenums="1"}
chamar_telegram("getMe")
```
