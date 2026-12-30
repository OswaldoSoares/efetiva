# `save_ocorrencia`

Salva a ocorrência, atualiza o status da nota e avisa o cliente.

## Fluxo de Execução

1. Salva a ocorrência.
2. Atualiza `StatusNota`.
3. Monta o texto e envia pelo Telegram.
4. A ocorrência continua salva mesmo se o envio falhar.

## Parâmetros

- `ocorrencia` (`dict`): Dados do formulário.
- `idcliente` (`str`): Id do cliente; sem grupo próprio, usa o grupo padrão.

## Retorno

- `str`: Texto do erro, ou vazio quando enviado.

## Dependências

- [`send_message`](send_message.md)

## Código da Função

```{py3 linenums="1"}
def save_ocorrencia(ocorrencia, idcliente):
    obj = NotasOcorrencias()
    obj.DataOcorrencia = ocorrencia["data_ocorrencia"]
    obj.TipoOcorrencia = ocorrencia["tipo_ocorrencia"]
    obj.DataAgendada = ocorrencia["data_agendade"]
    obj.Ocorrencia = ocorrencia["ocorrencia"]
    obj.idNotasClientes_id = ocorrencia["idnotaclientes"]
    obj.save()
    nota = NotasClientes.objects.get(
        idNotasClientes=ocorrencia["idnotaclientes"]
    )
    obj = nota
    obj.StatusNota = ocorrencia["tipo_ocorrencia"]
    obj.save(update_fields=["StatusNota"])
    if not ocorrencia["ocorrencia"]:
        ocorrencia["ocorrencia"] = "ENTREGA EFETUADA COM SUCESSO."
    texto = f"""
    Nota: {nota.NumeroNota} - Valor R$ {nota.Valor} - Peso: {nota.Peso} - Volume {nota.Volume}
    Emitente: {nota.Emitente}
    Endereço: {nota.Endereco_emi} - {nota.Bairro_emi} - CEP: {nota.CEP_emi} - {nota.Cidade_emi} - {nota.Estado_emi}
    Destinatário: {nota.Destinatario}
    Endereço: {nota.Endereco} - {nota.Bairro} - CEP: {nota.CEP} - {nota.Cidade} - {nota.Estado}
    Tipo de Ocorrência: {ocorrencia["tipo_ocorrencia"]}
    Ocorrência: {ocorrencia["ocorrencia"]}
    """
    return send_message(texto, idcliente)
```

## Exemplo de Uso

```{py3 linenums="1"}
erro = save_ocorrencia(ocorrencia, "11")
```
