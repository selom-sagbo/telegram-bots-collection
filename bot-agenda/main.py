import os
import sys
from dotenv import load_dotenv
from loguru import logger
from telegram import Update
from telegram.ext import ApplicationBuilder,CommandHandler,ContextTypes
logger.remove()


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

liste=[]

async def add(update:Update,context:ContextTypes.DEFAULT_TYPE):
    message=" ".join(context.args)
    liste.append(message)   
    await update.message.reply_text(f"{str(message)} a été ajouté avec succès")
    
async def show(update:Update,context:ContextTypes.DEFAULT_TYPE):
    
    resultat=liste
    await update.message.reply_text(str(resultat))

async def suppr(update:Update,context:ContextTypes.DEFAULT_TYPE):
    
    liste.clear()
    await update.message.reply_text("Liste Vidée avec succès")
    


   
app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("ajouter",add))
app.add_handler(CommandHandler("lister",show))
app.add_handler(CommandHandler("vider",suppr))

app.run_polling()