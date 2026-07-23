# 🔍 Bot Monitor

Bot de surveillance automatique combinant monitoring périodique et scraping à la demande. Surveille une URL cible toutes les 5 minutes et envoie le résultat sur Telegram, tout en permettant un scraping manuel via commande.

## Fonctionnalités

- Monitoring automatique toutes les 5 minutes avec envoi du résultat sur Telegram
- Commande `/scrape <url>` pour scraper n'importe quelle page à la demande
- Retry logic sur les erreurs HTTP (429, 503) — 3 tentatives max
- Scheduling via thread daemon (n'interfère pas avec le polling)
- Réponse aux mots clés ("aide")

## Stack

`python-telegram-bot` · `requests` · `schedule` · `threading` · `loguru` · `python-dotenv`

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

```bash
cp .env.example .env
```

Remplis `.env` avec tes valeurs :

```env
TELEGRAM_BOT_TOKEN=ton_token_ici
TELEGRAM_BOT_CHAT_ID=ton_chat_id_ici
```

## Lancement

```bash
python main.py
```

## Utilisation

- `/start` — active le bot et confirme qu'il est en ligne
- `/scrape https://example.com` — scrape la page et renvoie les 200 premiers caractères HTML
- Le monitoring automatique démarre dès le lancement et envoie un rapport toutes les 5 minutes
- Tape "aide" pour afficher les commandes disponibles
