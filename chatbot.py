reponses = {
    "salam": {
        "mots": ["salam", "slm", "bonjour", "ahlan"],
        "jawab": "Alikom Salam! Mrhba bik m3a 3yada dial docteur .",
    },
    "tman": {
        "mots": ["tman", "taman", "bchhal", "bch7al", "prix", "flous"],
        "jawab": "250DH l visite",
    },
    "wa9t": {
        "mots": ["wa9t", "w9t", "wa9tach", "kat7lou", "horaire"],
        "jawab": "kanhlo mn 9-12 ou mn 13-17 kanssdo",
    },
    "rdv": {
        "mots": ["rdv", "rendez-vous", "m3ad", "nchd", "n7jz"],
        "jawab": "mrhba ssbr lia nchof lik m3ach bach n3awnek",
    },
}

while True:
    so2al = input("Nta: ").lower()
    if so2al == "khrouj":
        break

    trouve = False
    for nom, info in reponses.items():
        for mot in info["mots"]:
            if mot in so2al:
                print("Bot:", info["jawab"])
                trouve = True
                break
        if trouve:
            break

    if not trouve:
        print("Bot: Smeh liya, ma fhmtch. Ktb: tman, wa9t, awla rdv")
        with open("inconnu.txt" , "a") as f:
            f.write(so2al + "\n")
