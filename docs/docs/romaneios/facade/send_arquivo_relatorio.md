# `send_arquivo_relatorio`

Envia o PDF do relatório de notas.

## Fluxo de Execução

1. Monta o nome do arquivo com o status.
2. Chama `send_upload`.

## Parâmetros

- `sort_status` (`str`): Status das notas.
- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `str`: Texto do erro, ou vazio quando enviado.

## Dependências

- [`send_upload`](send_upload.md)

## Código da Função

```{py3 linenums="1"}
def send_arquivo_relatorio(sort_status, idcliente):
    return send_upload(f"Notas {sort_status}.pdf", idcliente)
```

## Exemplo de Uso

```{py3 linenums="1"}
erro = send_arquivo_relatorio("PENDENTE", "11")
```
