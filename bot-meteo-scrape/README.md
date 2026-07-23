# 🌤️ Bot Météo/Scrape

Bot avec boutons inline combinant scraping web et affichage de données. Illustre l'utilisation des boutons inline avec `CallbackQueryHandler` et le téléchargement de contenu web.

## Fonctionnalités

- Boutons inline pour déclencher les actions
- Téléchargement et affichage de contenu web via `telecharger_url`
- Réponse aux mots clés

## Stack

`python-telegram-bot` · `requests` · `loguru` · `python-dotenv`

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

- `/start` — affiche le menu avec les boutons disponibles
- Bouton **Météo** — récupère et affiche les données météo
- Bouton **Scraper** — télécharge et affiche le contenu d'une page web
- Tape "aide" pour afficher les commandes disponibles
