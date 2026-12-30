# `send_upload`

Envia um PDF já salvo em `FileUpload`.

## Fluxo de Execução

1. Busca o arquivo pela descrição.
2. Envia pelo Telegram.
3. Devolve o erro em texto, se houver.

## Parâmetros

- `descricao_arquivo` (`str`): Descrição em `FileUpload`.
- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `str`: Texto do erro, ou vazio quando enviado.

## Dependências

- [`enviar_arquivo`](../telegram/enviar_arquivo.md)

## Código da Função

```{py3 linenums="1"}
def send_upload(descricao_arquivo, idcliente):
    arquivo = FileUpload.objects.filter(
        DescricaoUpload=descricao_arquivo
    ).first()
    if arquivo is None:
        return "Arquivo PDF não encontrado."
    try:
        telegram.enviar_arquivo(arquivo.uploadFile.path, idcliente)
    except telegram.TelegramErro as erro:
        return str(erro)
    return ""
```

## Exemplo de Uso

```{py3 linenums="1"}
erro = send_upload("Romaneio_00001.pdf", "11")
```
