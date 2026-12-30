# `adiciona_ocorrencia`

Valida e salva a ocorrência e devolve os cards atualizados.

## Fluxo de Execução

1. Valida o formulário.
2. Atualiza ou cria a ocorrência; só a criação avisa o cliente.
3. Monta o contexto, com `erro_telegram`.
4. Devolve os cards.

## Parâmetros

- `request` (`HttpRequest`): Requisição HTTP recebida do cliente.

## Retorno

- `JsonResponse`: Cards e, na falha do Telegram, o aviso.

## Dependências

- [`save_ocorrencia`](../facade/save_ocorrencia.md)
- [`create_data_ocorrencia_selecionada`](../facade/create_data_ocorrencia_selecionada.md)

## Código da Função

```{py3 linenums="1"}
def adiciona_ocorrencia(request):
    error, msg = facade.valida_ocorrencia(request)
    erro_telegram = ""
    ocorrencia_form = facade.read_ocorrencia_post(request)
    idocorrencia = request.POST.get("idocorrencia")
    idcliente = request.POST.get("idcliente")
    if not error:
        if idocorrencia:
            facade.update_ocorrencia(ocorrencia_form, idocorrencia)
        else:
            erro_telegram = facade.save_ocorrencia(
                ocorrencia_form, idcliente
            )
        ocorrencia_form = dict()
    idnota = request.POST.get("id_nota_clientes")
    idromaneio = facade.create_contexto_romaneio_tem_nota(idnota)
    notas = facade.create_contexto_ocorrencia_notas(idnota)
    ocorrencias = facade.create_contexto_seleciona_ocorrencia(idnota, "NumeroNota")
    hoje = str_hoje()
    contexto = {
        "notas": notas,
        "ocorrencias": ocorrencias,
        "hoje": hoje,
        "id_nota": idnota,
        "idcliente": idcliente,
        "statusnota": notas[0]["statusnota"],
    }
    contexto.update({"error": error, "erro_telegram": erro_telegram})
    contexto.update(msg)
    quantidade_notas = facade.create_contexto_quantidades_status(idcliente)
    contexto.update({"rotas": quantidade_notas[0]["rota"]})
    contexto.update({"cadastrada": quantidade_notas[0]["cadastrada"]})
    contexto.update({"pendente": quantidade_notas[0]["pendente"]})
    contexto.update({"recusada": quantidade_notas[0]["recusada"]})
    contexto.update({"coletada": quantidade_notas[0]["coletada"]})
    if idromaneio:
        notas_romaneio = facade.create_contexto_notas_romaneio(idromaneio)
        (
            quantidade_entregas,
            quantidade_falta,
        ) = facade.create_contexto_quantidade_entregas(notas_romaneio)
        romaneio = facade.create_contexto_seleciona_romaneio(idromaneio)
        contexto.update(
            {
                "notas_romaneio": notas_romaneio,
                "romaneios": romaneio,
                "quantidade_entregas": quantidade_entregas,
                "quantidade_falta": quantidade_falta,
            }
        )
    print(contexto)
    data = facade.create_data_ocorrencia_selecionada(request, contexto)
    return data
```

## Exemplo de Uso

```{py3 linenums="1"}
return adiciona_ocorrencia(request)
```
