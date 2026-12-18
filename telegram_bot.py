import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

reponses = {
    "salam": {
        "mots": ["salam", "slm", "bonjour", "ahlan"],
        "jawab": "Alikom Salam! Mrhba bik m3a 3yada khayaliya.",
    },
    "tman": {
        "mots": ["tman", "taman", "bchhal", "bch7al", "prix"],
        "jawab": "250DH l visite",
    },
    "wa9t": {
        "mots": ["wa9t", "wa9tach", "kat7lou", "horaire"],
        "jawab": "kanhlo mn 9-12 ou mn 13-17 kanssdo",
    },
    "rdv": {
        "mots": ["rdv", "rendez-vous", "m3ad", "nchd", "n7jz"],
        "jawab": "mrhba ssbr lia nchof lik m3ach bach n3awnek",
    },
}


def jawab(so2al):
    so2al = so2al.lower()
    for nom, info in reponses.items():
        for mot in info["mots"]:
            if mot in so2al:
                return info["jawab"]
    return "Smeh liya, ma fhmtch. Ktb: tman, wa9t, awla rdv"


async def repondre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    so2al = update.message.text
    await update.message.reply_text(jawab(so2al))


token = os.environ["TELEGRAM_TOKEN"]
app = Application.builder().token(token).build()
app.add_handler(MessageHandler(filters.TEXT, repondre))
print("Bot khdam...")
app.run_polling()