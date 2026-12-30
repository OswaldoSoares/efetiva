# `obter_chat_id`

Obtém o código do grupo que recebe as mensagens do cliente.

## Fluxo de Execução

1. Procura o grupo do cliente.
2. Se não houver, usa o grupo padrão (sem cliente).
3. Sem nenhum, gera `TelegramErro`.

## Parâmetros

- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `str`: Código do grupo.

## Dependências

- Nenhuma função documentada.

## Código da Função

```{py3 linenums="1"}
def obter_chat_id(idcliente):
    """Grupo do cliente ou, se não houver, o grupo padrão (sem cliente)."""
    grupos = GrupoTelegram.objects
    grupo = None
    if str(idcliente).isdigit():
        grupo = grupos.filter(idCliente=idcliente).first()
    grupo = grupo or grupos.filter(idCliente__isnull=True).first()
    if grupo is None:
        raise TelegramErro("Nenhum grupo do Telegram cadastrado.")
    return grupo.ChatId
```

## Exemplo de Uso

```{py3 linenums="1"}
obter_chat_id("11")
```
