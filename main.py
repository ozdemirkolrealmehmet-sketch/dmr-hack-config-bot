importos
fromtelegram importUpdate
fromtelegram.ext importApplication, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
CHANNEL = "@dmrhackconfig"

asyncdef start(update: Update, context: ContextTypes.DEFAULT_TYPE):
awaitupdate.message.reply_text(
"🔥 DMR HACK CONFIG kanalına hoş geldin!"
)

asyncdef announce(context: ContextTypes.DEFAULT_TYPE):
awaitcontext.bot.send_message(
chat_id=CHANNEL,
text="🔥 DMR HACK CONFIG\n\nYeni paylaşımlar için kanalımızı takip et!"
)

defmain():
ifnot TOKEN:
raiseValueError("BOT_TOKEN bulunamadı!")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.job_queue.run_repeating(
    announce,
    interval=21600,
    first=10
)

print("DMR HACK CONFIG BOT çalışıyor!")
app.run_polling()

ifname == "main":
main()
