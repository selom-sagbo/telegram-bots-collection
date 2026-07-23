# 📋 Bot Devis + Scraping

Bot de prise de devis avec scraping intégré à la fin de la conversation. L'utilisateur renseigne ses besoins étape par étape, puis le bot scrape automatiquement la première page du site cible et renvoie un aperçu HTML.

## Fonctionnalités

- Conversation 4 étapes : nom → URL → nombre de pages → format (CSV/JSON)
- Résumé complet du devis avant exécution
- Scraping automatique de la première page avec aperçu des 200 premiers caractères
- Retry logic sur les erreurs HTTP (429, 503) — 3 tentatives max
- Gestion propre des erreurs sans crash du bot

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

1. Lance `/devis`
2. Renseigne ton nom
3. Entre l'URL du site à scraper
4. Indique le nombre de pages
5. Choisis le format de livraison (CSV ou JSON)
6. Le bot résume et scrape la première page
