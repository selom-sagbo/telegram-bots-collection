# 🤖 Telegram Bots Collection — selom-sagbo

Collection de bots Telegram développés en Python dans le cadre de mon apprentissage et de mes projets freelance. Chaque bot illustre une compétence spécifique : automatisation, scraping, gestion de conversations, boutons inline, scheduling et monitoring.

---

## 📁 Structure du dépôt

```
telegram-bots-collection/
├── bot-assistant-freelance/
├── bot-devis-scraping/
├── bot-monitor/
├── bot-meteo-scrape/
├── bot-agenda/
├── bot-rappel/
└── README.md
```

---

## 🤖 Bots disponibles

### 1. Bot Assistant Freelance
> Bot professionnel complet avec menu interactif, prise de devis automatisée et monitoring en temps réel.

**Fonctionnalités :**
- Menu `/start` avec 3 boutons inline : Devis, Statut, Contact
- Conversation 3 étapes : nom → service → budget → résumé
- Statut du bot avec heure dynamique
- Message automatique toutes les 5 minutes via scheduling
- Réponse aux mots clés

**Stack :** `python-telegram-bot` · `schedule` · `threading` · `loguru` · `python-dotenv`

---

### 2. Bot Devis + Scraping
> Bot de prise de devis avec scraping intégré à la fin de la conversation.

**Fonctionnalités :**
- Conversation 4 étapes : nom → URL → nombre de pages → format (CSV/JSON)
- Résumé du devis
- Scraping automatique de la première page avec aperçu HTML
- Retry logic sur les erreurs HTTP (429, 503)

**Stack :** `python-telegram-bot` · `requests` · `loguru` · `python-dotenv`

---

### 3. Bot Monitor
> Bot de surveillance automatique combinant monitoring périodique et scraping à la demande.

**Fonctionnalités :**
- Scraping automatique toutes les 5 minutes avec envoi du résultat sur Telegram
- Commande `/scrape <url>` pour scraper à la demande
- Retry logic sur les erreurs HTTP
- Réponse aux mots clés

**Stack :** `python-telegram-bot` · `requests` · `schedule` · `threading` · `loguru` · `python-dotenv`

---

### 4. Bot Météo/Scrape
> Bot avec boutons inline combinant scraping et affichage de données.

**Fonctionnalités :**
- Boutons inline pour déclencher les actions
- Téléchargement et affichage de contenu web
- Réponse aux mots clés

**Stack :** `python-telegram-bot` · `requests` · `loguru` · `python-dotenv`

---

### 5. Bot Agenda
> Bot de gestion d'agenda personnel via commandes Telegram.

**Fonctionnalités :**
- `/ajouter` — ajouter un événement
- `/liste` — afficher tous les événements
- `/vider` — effacer l'agenda

**Stack :** `python-telegram-bot` · `loguru` · `python-dotenv`

---

### 6. Bot Rappel
> Bot d'envoi automatique de rappels périodiques.

**Fonctionnalités :**
- Envoi automatique de messages toutes les X minutes
- Scheduling via thread daemon
- Horodatage dynamique des rappels

**Stack :** `python-telegram-bot` · `requests` · `schedule` · `threading` · `loguru` · `python-dotenv`

---

## 🚀 Installation

### Prérequis
- Python 3.10+
- Un token bot Telegram (via [@BotFather](https://t.me/BotFather))

### Étapes

```bash
# Cloner le dépôt
git clone https://github.com/selom-sagbo/telegram-bots-collection.git
cd telegram-bots-collection

# Aller dans le dossier du bot voulu
cd bot-assistant-freelance

# Installer les dépendances
pip install -r requirements.txt

# Configurer les variables d'environnement
cp .env.example .env
# Remplir .env avec ton token et ton chat_id

# Lancer le bot
python main.py
```

---

## ⚙️ Configuration `.env`

```env
TELEGRAM_BOT_TOKEN=ton_token_ici
TELEGRAM_BOT_CHAT_ID=ton_chat_id_ici  # requis pour les bots avec scheduling
```

---

## 🛠️ Technologies utilisées

| Technologie | Usage |
|---|---|
| `python-telegram-bot` | Framework principal Telegram |
| `requests` | Requêtes HTTP et scraping |
| `schedule` + `threading` | Tâches automatiques périodiques |
| `loguru` | Logging structuré |
| `python-dotenv` | Gestion des variables d'environnement |

---

## 📬 Contact

**Selom SAGBO** — Étudiant ingénieur en informatique et télécommunications · EPAC, Bénin

- 📧 Email : [selomsagbo.eng@gmail.com](mailto:selomsagbo.eng@gmail.com)
- 💼 LinkedIn : *coming soon*
- 🐙 GitHub : [github.com/selom-sagbo](https://github.com/selom-sagbo)

---

*Projet en évolution continue — nouveaux bots ajoutés régulièrement.*
