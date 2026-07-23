
import asyncio
import os
import sys
import requests
import time
from dotenv import load_dotenv
from loguru import logger
from telegram import Update
from telegram.ext import ApplicationBuilder,CommandHandler,ConversationHandler,ContextTypes,MessageHandler,filters

logger.remove()

previous={ 
    "aide":"Commandes disponibles:/devis"
}


load_dotenv()
TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")


variables_manquantes=[]
if not TOKEN:
    variables_manquantes.append(TOKEN)
    
if variables_manquantes:    
    erreurs=",".join(variables_manquantes)
    logger.error(f"Aucun token n'a été trouvé. Voici ce qui a été trouvé {erreurs}")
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

async def response(update:Update,context:ContextTypes.DEFAULT_TYPE):
    message=update.message.text.lower()
    for mot,result in previous.items():
        if mot in message:
            await update.message.reply_text(result)
            return
    await update.message.reply_text("Je n'ai pas compris")

NOM,URL,NBRE_PAGES,FORMAT=range(4)

async def start(update,context):
     await update.message.reply_text("Quel est votre nom")
     return NOM
 
async def get_name(update,context):
    context.user_data["NOM"]=update.message.text
    await update.message.reply_text("Quel site voulez-vous scraper?")
    return URL

async def get_url(update,context):
    context.user_data["URL"]=update.message.text
    await update.message.reply_text("Combien de pages seront scrapées suivant vos exigences?")
    return NBRE_PAGES

async def get_nbre_pages(update,context):
    context.user_data["NBRE_PAGES"]=update.message.text
    await update.message.reply_text("Quel format de livraison souhaitez-vous? (CSV/JSON)")
    return FORMAT

async def get_format(update,context):
    nom=context.user_data["NOM"]
    url=context.user_data["URL"]
    nbre_de_pages= context.user_data["NBRE_PAGES"]
    context.user_data["FORMAT"]=update.message.text
    format=context.user_data["FORMAT"]
    await update.message.reply_text(f"Nom : {nom} | Url : {url} | Nombre de pages à scraper : {nbre_de_pages} | Format: {format}") 
    await asyncio.sleep(2)
    await update.message.reply_text(f"Début du scraping de {nbre_de_pages} pages depuis l'url {url}")
    session=requests.Session()
    response=telecharger_url(url,session)
    if response is None:
       await update.message.reply_text(f"Erreur lors du scraping depuis l'url {url}. Veuillez tapez /devis")
       return ConversationHandler.END   
    r=response.text 
    await update.message.reply_text("Scraping presque achevé............")
    if r:
        await update.message.reply_text(f"Voici votre HTML \n\n {r[:200]}")
        await update.message.reply_text("Fin du scraping") 
    return ConversationHandler.END

conv_handler=ConversationHandler(
    entry_points=[CommandHandler("devis",start)],
    states={
        NOM:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_name)],
        URL:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_url)],
        NBRE_PAGES:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_nbre_pages)],
        FORMAT:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_format)],
            
    },
    fallbacks=[]
)

app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(conv_handler)
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,response))


app.run_polling()