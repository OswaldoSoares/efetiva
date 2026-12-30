# `enviar_arquivo`

Envia um arquivo ao grupo do cliente.

## Fluxo de Execução

1. Obtém o grupo.
2. Abre o arquivo e chama `sendDocument`.
3. Arquivo ausente gera `TelegramErro`.

## Parâmetros

- `caminho` (`str`): Caminho do arquivo.
- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `result` da resposta do Telegram.

## Dependências

- [`obter_chat_id`](obter_chat_id.md)
- [`chamar_telegram`](chamar_telegram.md)

## Código da Função

```{py3 linenums="1"}
def enviar_arquivo(caminho, idcliente):
    dados = {"chat_id": obter_chat_id(idcliente)}
    try:
        with open(caminho, "rb") as arquivo:
            return chamar_telegram(
                "sendDocument", dados, {"document": arquivo}
            )
    except OSError:
        raise TelegramErro("Arquivo PDF não encontrado.") from None
```

## Exemplo de Uso

```{py3 linenums="1"}
enviar_arquivo("/caminho/Romaneio_00001.pdf", "11")
```
