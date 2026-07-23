import sys
import os 
import time
import requests

from loguru import logger 
from dotenv import load_dotenv
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CallbackQueryHandler,CommandHandler,ContextTypes,filters,MessageHandler

logger.remove()

load_dotenv()
TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")
variables_manquantes=[]
if not TOKEN:
    variables_manquantes.append(TOKEN)
if variables_manquantes:
    erreurs=variables_manquantes
    logger.error(f"Aucun token trouvé. Voici ce qui a été trouvé {erreurs}")
    sys.exit(1)
logger.info("Token trouvé")


def telecharger_url(url: str, session: requests.Session):
    max_tentatives = 3
    attente_blocage = 5
    for tentative in range(max_tentatives):
        try:
            r = session.get(url, timeout=20)
            if r.status_code in [429, 503]:
                logger.warning(f"Blocage {url} | Statut: {r.status_code} | Tentative: {tentative+1}/{max_tentatives}")
                time.sleep(attente_blocage)
                continue
            r.raise_for_status()
            return r
        except requests.exceptions.RequestException as e:
            logger.warning(f"Erreur HTTP: {e}")
            time.sleep(3)
    return None


async def menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
    keyboard=[
        [InlineKeyboardButton("Météo",callback_data="météo")],
        [InlineKeyboardButton("Scrape",callback_data="scrape")],
    ]
    
    markup=InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Choisis ton action ",reply_markup=markup)
    
async def button_click(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query=update.callback_query
    await query.answer()
    
    if query.data=="météo":
        context.user_data["action"]="météo"
        await query.edit_message_text("La météo n'est pas encore disponible.")
    elif query.data=="scrape":
        context.user_data["action"]="scrape"
        await query.edit_message_text("Envoie l'url du site à scraper")
        
    
async def action(update:Update,context:ContextTypes.DEFAULT_TYPE):
    action=context.user_data.get("action")
    url=update.message.text 
    
    if action=="météo":
        await update.message.reply_text("La météo n'est pas encore disponible.")
    elif action=="scrape":
        await update.message.reply_text(f"Starting of scraping to {url} ")
        session=requests.Session()
        response=telecharger_url(url,session)
        if response is None:
           await update.message.reply_text(f"Erreur lors du scraping de {url}. Tapez /menu") 
           sys.exit(1)
        r=response.text
        await update.message.reply_text(f"Scraping to {url} is finished \n\nThis is your HTLM\n\n {r[:200]}") 
        
app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("menu",menu))
app.add_handler(CallbackQueryHandler(button_click))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,action))

app.run_polling()
     