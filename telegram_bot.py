import os
import requests
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

url = "https://api.open-meteo.com/v1/forecast"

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

villes = {
    "ouarzazate": (30.92, -6.89),
    "casablanca": (33.57, -7.59),
}


def t9s(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true",
    }
    r = requests.get(url, params=params, timeout=10)
    data = r.json()
    return data["current_weather"]["temperature"]


def jawab(so2al):
    so2al = so2al.lower()
    for ville, (lat, lon) in villes.items():
        if ville in so2al:
            temp = t9s(lat, lon)
            return f"Daraja f {ville.capitalize()}: {temp}°C"
    for nom, info in reponses.items():
        for mot in info["mots"]:
            if mot in so2al:
                return info["jawab"]
    return "Smeh liya, ma fhmtch. Ktb: tman, wa9t, rdv, awla t9s + smit mdina"


async def repondre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    so2al = update.message.text
    await update.message.reply_text(jawab(so2al))


token = os.environ["TELEGRAM_TOKEN"]
app = Application.builder().token(token).build()
app.add_handler(MessageHandler(filters.TEXT, repondre))
print("Bot khdam...")
app.run_polling()