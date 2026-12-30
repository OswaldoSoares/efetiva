# `create_data_ocorrencia_selecionada`

Monta os cards após salvar a ocorrência e avisa se o Telegram falhou.

## Fluxo de Execução

1. Gera os HTMLs das ocorrências, do romaneio e das quantidades.
2. Se houver `erro_telegram`, inclui `mensagem` e `tipo`.

## Parâmetros

- `request` (`HttpRequest`): Requisição HTTP recebida do cliente.
- `contexto` (`dict`): Dados dos cards e `erro_telegram`.

## Retorno

- `JsonResponse`: Cards e, na falha, o aviso.

## Dependências

- Nenhuma função documentada.

## Código da Função

```{py3 linenums="1"}
def create_data_ocorrencia_selecionada(request, contexto):
    data = dict()
    html_lista_ocorrencia(request, contexto, data)
    html_lista_notas_romaneio(request, contexto, data)
    html_quantidade_notas(request, contexto, data)
    if contexto.get("erro_telegram"):
        data["mensagem"] = (
            "Ocorrência salva, mas o cliente NÃO foi avisado: "
            + contexto["erro_telegram"]
        )
        data["tipo"] = "error"
    return JsonResponse(data)
```

## Exemplo de Uso

```{py3 linenums="1"}
return create_data_ocorrencia_selecionada(request, contexto)
```
