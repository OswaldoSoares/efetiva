# `send_arquivo`

Envia o PDF do romaneio.

## Fluxo de Execução

1. Monta o nome do arquivo com 5 dígitos.
2. Chama `send_upload`.

## Parâmetros

- `romaneio` (`str`): Número do romaneio.
- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `str`: Texto do erro, ou vazio quando enviado.

## Dependências

- [`send_upload`](send_upload.md)

## Código da Função

```{py3 linenums="1"}
def send_arquivo(romaneio, idcliente):
    return send_upload(f"Romaneio_{str(romaneio).zfill(5)}.pdf", idcliente)
```

## Exemplo de Uso

```{py3 linenums="1"}
erro = send_arquivo("1", "11")
```
