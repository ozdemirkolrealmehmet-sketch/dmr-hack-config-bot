importos
fromtelegram importUpdate
fromtelegram extimport Application, CommandHandler, ContextTypes

TOKEN = osenviron getBOTTOKENstrip
CHANNEL = @dmrhackconfig

asyncdefstartupdate: Update, context: ContextTypeDEFAULT_TYPE):
    awaitupdatemessagereplytext
    DMR HACK CONFIG kanalına hoş geldin!")

asyncdefannouncecontext: ContextTypesDEFAULT_TYPE):
    awaitcontextbotsendmessage
        chat_id=CHANNEL,
        text=DMR HACK CONFIG\n\nYeni paylaşımlar için kanalımızı takip et!"
    )

defmain:
    ifnotTOKEN:
        raiseValueErrorBOT_TOKEN bulunamadı!")

    app = ApplicationbuildertokenTOKENbuild
    appaddhandlerCommandHandlerstartstart))

    appjobqueuerunrepeating
        announce,
        interval21600,
        first10
    )

    printDMR HACK CONFIG BOT çalış
