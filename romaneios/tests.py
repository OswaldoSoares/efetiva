import json
from unittest.mock import patch

import pytest
import requests
from clientes.models import Cliente
from django.core.exceptions import ValidationError
from django.core.management import call_command

from romaneios import telegram
from romaneios.models import GrupoTelegram

TOKEN = "123:segredo"


@pytest.fixture
def facade(db):
    # minutas/forms.py consulta o banco ao ser importado.
    from romaneios import facade

    return facade


@pytest.fixture
def cliente(db, settings):
    settings.TELEGRAM_BOT_TOKEN = TOKEN
    GrupoTelegram.objects.create(Nome="Operacional", ChatId="-1")
    cliente = Cliente.objects.create(Fantasia="teste", Nome="teste")
    GrupoTelegram.objects.create(Nome="Teste", ChatId="-2", idCliente=cliente)
    return cliente


@pytest.fixture
def post():
    with patch("romaneios.telegram.requests.post") as post:
        post.return_value.json.return_value = {"ok": True, "result": {}}
        yield post


def test_envia_para_o_grupo_do_cliente(facade, cliente, post):
    assert facade.send_message("oi", str(cliente.pk)) == ""
    assert post.call_args[1]["data"] == {"chat_id": "-2", "text": "oi"}


@pytest.mark.parametrize("idcliente", ["99999", "", None, "undefined"])
def test_cliente_sem_grupo_usa_o_padrao(facade, cliente, post, idcliente):
    assert facade.send_message("oi", idcliente) == ""
    assert post.call_args[1]["data"]["chat_id"] == "-1"


def test_recusa_do_telegram_chega_ao_usuario(facade, cliente, post):
    post.return_value.json.return_value = {
        "ok": False,
        "description": "Bad Request: FROZEN_METHOD_INVALID",
    }
    erro = facade.send_message("oi", str(cliente.pk))
    assert "congelado" in erro
    dados = json.loads(facade.create_data_send_arquivo(erro).content)
    assert dados["tipo"] == "error"


def test_falha_de_rede_nao_expoe_o_token(facade, cliente, post, caplog):
    post.side_effect = requests.ConnectionError("url com " + TOKEN)
    erro = facade.send_message("oi", str(cliente.pk))
    assert erro == "Sem resposta do Telegram."
    assert TOKEN not in caplog.text


def test_sem_token_avisa(facade, cliente, post, settings):
    settings.TELEGRAM_BOT_TOKEN = ""
    assert "não configurado" in facade.send_message("oi", "1")
    post.assert_not_called()


def test_envia_arquivo(cliente, post, tmp_path):
    pdf = tmp_path / "Romaneio_00001.pdf"
    pdf.write_bytes(b"pdf")
    telegram.enviar_arquivo(str(pdf), str(cliente.pk))
    assert post.call_args[0][0].endswith("/sendDocument")
    assert post.call_args[1]["data"] == {"chat_id": "-2"}


def test_pdf_inexistente_avisa(facade, cliente, post):
    assert "não encontrado" in facade.send_arquivo(1, str(cliente.pk))
    post.assert_not_called()


def test_so_existe_um_grupo_padrao(cliente):
    with pytest.raises(ValidationError):
        GrupoTelegram(Nome="Outro", ChatId="-3").full_clean()


def test_comando_lista_grupos(cliente, post, capsys):
    grupo = {"id": -9, "type": "group", "title": "Novo"}
    post.return_value.json.side_effect = [
        {"ok": True, "result": {"username": "efetiva_bot"}},
        {
            "ok": True,
            "result": [{"update_id": 1, "my_chat_member": {"chat": grupo}}],
        },
    ]
    call_command("telegram_grupos", skip_checks=True)
    assert "-9  Novo" in capsys.readouterr().out


@pytest.mark.parametrize("ok, tipo", [(True, "success"), (False, "error")])
def test_view_informa_o_resultado(facade, cliente, post, rf, ok, tipo):
    from romaneios import views

    post.return_value.json.return_value = {"ok": ok, "result": {}}
    with patch.object(facade.FileUpload.objects, "filter") as filtro:
        filtro.return_value.first.return_value.uploadFile.path = __file__
        resposta = views.envia_telegram_romaneio(
            rf.get("/", {"Romaneio": "1", "idCliente": str(cliente.pk)})
        )
    assert json.loads(resposta.content)["tipo"] == tipo


@pytest.mark.parametrize("ok", [True, False])
def test_ocorrencia_e_salva_mesmo_sem_telegram(facade, cliente, post, ok):
    from romaneios.models import NotasClientes, NotasOcorrencias

    post.return_value.json.return_value = {"ok": ok, "result": {}}
    nota = NotasClientes.objects.create(
        idCliente=cliente,
        DataColeta="2026-12-30",
        NumeroNota="1",
        **dict.fromkeys(
            ("Destinatario", "Endereco", "Bairro", "Contato", "Informa"), ""
        )
    )
    ocorrencia = {
        "data_ocorrencia": "2026-12-30",
        "tipo_ocorrencia": "PENDENTE",
        "data_agendade": "2026-12-30",
        "ocorrencia": "",
        "idnotaclientes": nota.pk,
    }
    erro = facade.save_ocorrencia(ocorrencia, str(cliente.pk))
    assert bool(erro) is not ok
    assert NotasOcorrencias.objects.count() == 1
