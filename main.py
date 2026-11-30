import os

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@dmrhackconfig"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(
"Merhaba! DMR HACK CONFIG kanalına hoş geldin!"
)

ContextTypes.DEFAULT_TYPE
await context.bot.send_message(
chat_id=CHANNEL,
text="DMR HACK CONFIG\n\nYeni paylaşımlar için kanalımızı takipte kal!"
)

async def post_init(app):
app.job_queue.run_repeating(
announce,
interval=21600,
first=21600
)

app = (
Application.builder()
.token(TOKEN)
.post_init(post_init)
.build()
)

app.add_handler(CommandHandler("start", start))

app.run_polling()
