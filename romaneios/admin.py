from django.contrib import admin

from romaneios.models import GrupoTelegram


@admin.register(GrupoTelegram)
class GrupoTelegramAdmin(admin.ModelAdmin):
    list_display = ("Nome", "idCliente", "ChatId")
