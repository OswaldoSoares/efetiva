# `envia_telegram_relatorio`

Envia o PDF do relatório de notas ao grupo do cliente.

## Fluxo de Execução

1. Lê `status` e `idCliente` do GET.
2. Envia o arquivo.
3. Devolve o resultado.

## Parâmetros

- `request` (`HttpRequest`): Requisição HTTP recebida do cliente.

## Retorno

- `JsonResponse`: Resultado do envio.

## Dependências

- [`send_arquivo_relatorio`](../facade/send_arquivo_relatorio.md)
- [`create_data_send_arquivo`](../facade/create_data_send_arquivo.md)

## Código da Função

```{py3 linenums="1"}
def envia_telegram_relatorio(request):
    sort_nota = request.GET.get("status")
    idcliente = request.GET.get("idCliente")
    erro = facade.send_arquivo_relatorio(sort_nota, idcliente)
    data = facade.create_data_send_arquivo(erro)
    return data
```

## Exemplo de Uso

```{py3 linenums="1"}
return envia_telegram_relatorio(request)
```
