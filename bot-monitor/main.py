import os
import sys
import requests
import schedule
import time
import threading
from dotenv import load_dotenv
from loguru import logger
from telegram import Update
from telegram.ext import ApplicationBuilder,CommandHandler,ContextTypes,MessageHandler,filters

logger.remove()

previous={ 
    "aide":"Commandes disponibles:/start, /scrape"
}




load_dotenv()
TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID=os.getenv("TELEGRAM_BOT_CHAT_ID")

variables_manquantes=[]
if not TOKEN:
    variables_manquantes.append(TOKEN)
if not CHAT_ID:
    variables_manquantes.append(CHAT_ID)
    
if variables_manquantes:    
    erreurs=",".join(variables_manquantes)
    logger.error(f"Aucun token/chat_id n'a été trouvé. Voici ce qui a été trouvé {erreurs}")
    sys.exit(1)
logger.info("Token/chat_id trouvé")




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

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    
    await update.message.reply_text("Bot Activé")

async def response(update:Update,context:ContextTypes.DEFAULT_TYPE):
    message=update.message.text.lower()
    for mot,response in previous.items():
        if mot in message:
            await update.message.reply_text(response)
            return
    await update.message.reply_text("Je n'ai pas compris")
    
async def scrape(update:Update,context:ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /scrape <url>")
        return
    url=context.args[0]
    await update.message.reply_text(f"Bot actif. Scraping at {url}")
    session=requests.Session()
    response=telecharger_url(url,session)
    if response is None:
        await update.message.reply_text("Erreur. Scraping failed. Retry /scrape <url> ")
    r=response.text[:200]
    await update.message.reply_text(f"Srcaping succeeded.\n This is HTML:\n \n {r}")
    
def monitor():
    url = "https://books.toscrape.com"  
    session = requests.Session()
    r = telecharger_url(url, session)
    if r is None:
        return
    contenu = r.text[:200]
    requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data={
        "chat_id": CHAT_ID,
        "text": f"Monitor :\n\n{contenu}"
    })

    
def lancer_schedule():
    schedule.every(5).minutes.do(monitor)
    while True:
        schedule.run_pending()
        time.sleep(1)
        
thread=threading.Thread(target=lancer_schedule,daemon=True)
thread.start()
monitor()
    
app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CommandHandler("scrape",scrape))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,response))

app.run_polling()