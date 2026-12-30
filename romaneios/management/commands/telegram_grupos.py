from django.core.management.base import BaseCommand, CommandError

from romaneios.telegram import TelegramErro, chamar_telegram


class Command(BaseCommand):
    help = "Mostra o bot configurado e o código dos grupos vistos por ele."

    def handle(self, *args, **options):
        try:
            bot = chamar_telegram("getMe")
            atualizacoes = chamar_telegram("getUpdates")
        except TelegramErro as erro:
            raise CommandError(str(erro))
        self.stdout.write("Bot: @{}".format(bot["username"]))
        grupos = {}
        for atualizacao in atualizacoes:
            for evento in atualizacao.values():
                chat = evento.get("chat") if isinstance(evento, dict) else None
                if chat and chat["type"] in ("group", "supergroup"):
                    grupos[chat["id"]] = chat["title"]
        for chat_id, titulo in grupos.items():
            self.stdout.write("{}  {}".format(chat_id, titulo))
        if not grupos:
            self.stdout.write(
                "Nenhum grupo recente. Adicione o bot ao grupo (ou envie "
                "/start@{} nele) e rode de novo.".format(bot["username"])
            )
