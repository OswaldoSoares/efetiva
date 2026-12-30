# Telegram no Romaneio

O token do bot fica no `.env` e os grupos ficam no cadastro **Romaneios → Grupos do Telegram** do admin (`/admin/`).

## Trocar o bot

1. Crie o bot no @BotFather e adicione-o aos grupos.
2. Troque `TELEGRAM_BOT_TOKEN` em `transefetiva/settings/.env` no servidor. Nunca coloque o token no Git.
3. Reinicie o gunicorn.
4. Rode `python manage.py telegram_grupos` para conferir qual bot está em uso.

Os códigos dos grupos não mudam ao trocar o bot.

## Adicionar um cliente

1. Crie o grupo no Telegram e adicione o bot.
2. Rode `python manage.py telegram_grupos` para ver o código do grupo.
3. Cadastre o grupo no admin, escolhendo o cliente. Não precisa alterar código nem reiniciar.

Cliente sem grupo usa o grupo padrão, que é o cadastro com o cliente em branco (Operacional).

## Quando o envio falha

A tela mostra o motivo e o log registra a resposta do Telegram. A ocorrência continua salva, mas a mensagem não é reenviada sozinha.
