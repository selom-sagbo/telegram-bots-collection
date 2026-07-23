# 📅 Bot Agenda

Bot de gestion d'agenda personnel via commandes Telegram. Permet d'ajouter, consulter et effacer des événements directement depuis Telegram.

## Fonctionnalités

- `/ajouter <événement>` — ajouter un événement à l'agenda
- `/liste` — afficher tous les événements enregistrés
- `/vider` — effacer tous les événements

## Stack

`python-telegram-bot` · `loguru` · `python-dotenv`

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
```

## Lancement

```bash
python main.py
```

## Utilisation

```
/start                        → active le bot
/ajouter Réunion vendredi 10h → ajoute un événement
/ajouter Appel client lundi   → ajoute un autre événement
/liste                        → affiche tous les événements enregistrés
/vider                        → efface tous les événements
```
