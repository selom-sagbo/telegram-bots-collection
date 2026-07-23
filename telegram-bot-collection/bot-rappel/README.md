# ⏰ Bot Rappel

Bot d'envoi automatique de rappels périodiques sur Telegram. Envoie un message horodaté à intervalle régulier via un thread daemon en arrière-plan.

## Fonctionnalités

- Envoi automatique de rappels toutes les X minutes
- Horodatage dynamique de chaque rappel
- Scheduling via thread daemon (non bloquant)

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

- `/start` — active le bot et démarre les rappels automatiques
- Le bot envoie automatiquement un message horodaté toutes les X minutes sur ton chat Telegram
- Aucune interaction manuelle requise après le lancement — tout est automatisé
