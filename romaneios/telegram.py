"""Envio de mensagens e arquivos pelo Telegram.

O token fica somente no arquivo .env (TELEGRAM_BOT_TOKEN) e os grupos no
cadastro "Grupos do Telegram" do admin.
"""
import logging

import requests
from django.conf import settings

from romaneios.models import GrupoTelegram

logger = logging.getLogger(__name__)

URL_API = "https://api.telegram.org/bot{}/{}"

MENSAGENS_ERRO = (
    ("frozen", "O bot do Telegram está congelado."),
    ("unauthorized", "Token do Telegram inválido."),
    ("chat not found", "Grupo do Telegram não encontrado."),
    ("kicked", "O bot foi removido do grupo do Telegram."),
    ("not a member", "O bot não está no grupo do Telegram."),
    ("not enough rights", "O bot não tem permissão para enviar no grupo."),
    ("upgraded to a supergroup", "O código do grupo do Telegram mudou."),
)


class TelegramErro(Exception):
    """Falha no Telegram, com texto que pode ser mostrado ao usuário."""


def chamar_telegram(metodo, dados=None, arquivos=None):
    token = settings.TELEGRAM_BOT_TOKEN
    if not token:
        raise TelegramErro("Token do Telegram não configurado.")
    try:
        resposta = requests.post(
            URL_API.format(token, metodo),
            data=dados,
            files=arquivos,
            timeout=(5, 30),
        ).json()
    except (requests.RequestException, ValueError) as erro:
        # O texto do erro contém a URL com o token: registra só o tipo.
        logger.error("Telegram %s: %s", metodo, type(erro).__name__)
        raise TelegramErro("Sem resposta do Telegram.") from None
    if resposta.get("ok"):
        return resposta["result"]
    descricao = resposta.get("description", "")
    logger.error(
        "Telegram %s: %s %s", metodo, descricao, resposta.get("parameters", "")
    )
    for trecho, mensagem in MENSAGENS_ERRO:
        if trecho in descricao.lower():
            raise TelegramErro(mensagem)
    raise TelegramErro("O Telegram recusou o envio.")


def obter_chat_id(idcliente):
    """Grupo do cliente ou, se não houver, o grupo padrão (sem cliente)."""
    grupos = GrupoTelegram.objects
    grupo = None
    if str(idcliente).isdigit():
        grupo = grupos.filter(idCliente=idcliente).first()
    grupo = grupo or grupos.filter(idCliente__isnull=True).first()
    if grupo is None:
        raise TelegramErro("Nenhum grupo do Telegram cadastrado.")
    return grupo.ChatId


def enviar_mensagem(texto, idcliente):
    dados = {"chat_id": obter_chat_id(idcliente), "text": texto}
    return chamar_telegram("sendMessage", dados)


def enviar_arquivo(caminho, idcliente):
    dados = {"chat_id": obter_chat_id(idcliente)}
    try:
        with open(caminho, "rb") as arquivo:
            return chamar_telegram(
                "sendDocument", dados, {"document": arquivo}
            )
    except OSError:
        raise TelegramErro("Arquivo PDF não encontrado.") from None
