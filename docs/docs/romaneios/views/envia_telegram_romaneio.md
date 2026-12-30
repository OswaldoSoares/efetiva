# `envia_telegram_romaneio`

Envia o PDF do romaneio ao grupo do cliente.

## Fluxo de Execução

1. Lê `Romaneio` e `idCliente` do GET.
2. Envia o arquivo.
3. Devolve o resultado.

## Parâmetros

- `request` (`HttpRequest`): Requisição HTTP recebida do cliente.

## Retorno

- `JsonResponse`: Resultado do envio.

## Dependências

- [`send_arquivo`](../facade/send_arquivo.md)
- [`create_data_send_arquivo`](../facade/create_data_send_arquivo.md)

## Código da Função

```{py3 linenums="1"}
def envia_telegram_romaneio(request):
    rom = request.GET.get("Romaneio")
    idcliente = request.GET.get("idCliente")
    erro = facade.send_arquivo(rom, idcliente)
    data = facade.create_data_send_arquivo(erro)
    return data
```

## Exemplo de Uso

```{py3 linenums="1"}
return envia_telegram_romaneio(request)
```
