# `enviar_mensagem`

Envia um texto ao grupo do cliente.

## Fluxo de Execução

1. Obtém o grupo.
2. Chama `sendMessage`.

## Parâmetros

- `texto` (`str`): Mensagem.
- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `result` da resposta do Telegram.

## Dependências

- [`obter_chat_id`](obter_chat_id.md)
- [`chamar_telegram`](chamar_telegram.md)

## Código da Função

```{py3 linenums="1"}
def enviar_mensagem(texto, idcliente):
    dados = {"chat_id": obter_chat_id(idcliente), "text": texto}
    return chamar_telegram("sendMessage", dados)
```

## Exemplo de Uso

```{py3 linenums="1"}
enviar_mensagem("Olá", "11")
```
