from django.db import migrations

GRUPOS = (
    (None, "Operacional", "-785462150"),
    (11, "LogCatavento", "-666092318"),
    (5, "Catavento Suporte CIA", "-5307964381"),
    (7, "Kite", "-994748069"),
    (79, "Unifrio", "-5434321506"),
)


def cadastra_grupos(apps, schema_editor):
    Cliente = apps.get_model("clientes", "Cliente")
    GrupoTelegram = apps.get_model("romaneios", "GrupoTelegram")
    for idcliente, nome, chat_id in GRUPOS:
        if idcliente and not Cliente.objects.filter(pk=idcliente).exists():
            continue
        GrupoTelegram.objects.create(
            idCliente_id=idcliente, Nome=nome, ChatId=chat_id
        )


class Migration(migrations.Migration):

    dependencies = [("romaneios", "0017_grupotelegram")]

    operations = [
        migrations.RunPython(cadastra_grupos, migrations.RunPython.noop)
    ]
