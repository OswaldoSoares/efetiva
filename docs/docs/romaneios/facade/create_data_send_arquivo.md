# `create_data_send_arquivo`

Monta a resposta com o aviso de enviado ou de erro.

## Fluxo de Execução

1. Com erro, devolve aviso do tipo `error`.
2. Sem erro, devolve aviso do tipo `success`.

## Parâmetros

- `erro` (`str`): Texto do erro, ou vazio.

## Retorno

- `JsonResponse`: `send_arquivo`, `mensagem` e `tipo`.

## Dependências

- Nenhuma função documentada.

## Código da Função

```{py3 linenums="1"}
def create_data_send_arquivo(erro):
    if erro:
        return JsonResponse(
            {
                "send_arquivo": "ERRO",
                "mensagem": f"NÃO ENVIADO: {erro}",
                "tipo": "error",
            }
        )
    return JsonResponse(
        {
            "send_arquivo": "OK",
            "mensagem": "Enviado pelo Telegram.",
            "tipo": "success",
        }
    )
```

## Exemplo de Uso

```{py3 linenums="1"}
return create_data_send_arquivo("")
```
