# `send_message`

Envia a mensagem e devolve o erro em texto, sem interromper o sistema.

## Fluxo de Execução

1. Envia pelo Telegram.
2. Converte `TelegramErro` em texto.

## Parâmetros

- `message` (`str`): Mensagem.
- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `str`: Texto do erro, ou vazio quando enviado.

## Dependências

- [`enviar_mensagem`](../telegram/enviar_mensagem.md)

## Código da Função

```{py3 linenums="1"}
def send_message(message, idcliente):
    try:
        telegram.enviar_mensagem(message, idcliente)
    except telegram.TelegramErro as erro:
        return str(erro)
    return ""
```

## Exemplo de Uso

```{py3 linenums="1"}
erro = send_message("Olá", "11")
```
