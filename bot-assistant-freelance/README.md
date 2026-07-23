# 🤖 Bot Assistant Freelance

Bot professionnel complet avec menu interactif, prise de devis automatisée et monitoring en temps réel. Conçu pour illustrer l'intégration de boutons inline, ConversationHandler et scheduling dans un seul bot.

## Fonctionnalités

- Menu `/start` avec 3 boutons inline : Devis, Statut, Contact
- Conversation 3 étapes : nom → service → budget → résumé
- Statut du bot avec heure dynamique
- Message automatique toutes les 5 minutes via scheduling
- Réponse aux mots clés ("aide")

## Stack

`python-telegram-bot` · `schedule` · `threading` · `loguru` · `python-dotenv`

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

- `/start` — affiche le menu principal avec les 3 boutons
- Bouton **Devis** — lance la conversation en 3 étapes :
  1. Entre ton nom
  2. Décris la prestation souhaitée
  3. Indique ton budget → le bot résume ta demande
- Bouton **Statut** — affiche l'état du bot et l'heure de la dernière vérification
- Bouton **Contact** — affiche les coordonnées de contact
- Tape "aide" pour afficher les commandes disponibles
- Le bot envoie automatiquement "Bot opérationnel ✅" toutes les 5 minutes
