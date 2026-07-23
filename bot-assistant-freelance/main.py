
import os 
import sys
import requests
import schedule
import time
import threading 

from loguru import logger 
from dotenv import load_dotenv
from datetime import datetime 
from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder,CommandHandler,ConversationHandler,ContextTypes,CallbackQueryHandler,filters,MessageHandler


logger.remove()

load_dotenv()
TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")
variables_manquantes=[]
if not TOKEN:
    variables_manquantes.append(TOKEN)
if variables_manquantes:
    erreurs=variables_manquantes 
    logger.error(f"Aucun token trouvé. Voici ce qui est trouvé {erreurs}")
    sys.exit(1)
logger.info("Token trouvé")

CHAT_ID = os.getenv("TELEGRAM_BOT_CHAT_ID")

def rapport():
    requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data={
        "chat_id": CHAT_ID,
        "text": "Bot opérationnel ✅"
    })

def lancer_schedule():
    schedule.every(5).minutes.do(rapport)
    while True:
        schedule.run_pending()
        time.sleep(1)

thread = threading.Thread(target=lancer_schedule, daemon=True)
thread.start()




previous={
    "aide":"Commandes disponibles:/start, 'devis', 'statut', 'contact' "
}    


async def response(update:Update,context:ContextTypes.DEFAULT_TYPE):
    message=update.message.text.lower()
    for mot,response in previous.items():
        if mot in message:
            await update.message.reply_text(response)
            return
    await update.message.reply_text("Je n'ai pas compris")
    

async def menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
    keyboard=[
        [InlineKeyboardButton("Devis",callback_data="devis")],
        [InlineKeyboardButton("Statut",callback_data="statut")],
        [InlineKeyboardButton("Contact",callback_data="contact")],
    ]
    
    markup=InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Choisis une action",reply_markup=markup)
    

NOM,SERVICE,BUDGET=range(3)    
async def button_click(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query=update.callback_query
    await query.answer()
   
    context.user_data["devis"]="devis"
    await query.edit_message_text("Quel est votre nom")
    return NOM
   

# Handler séparé pour statut et contact
async def button_statut_contact(update, context):
    query = update.callback_query
    await query.answer()
    hour = datetime.now().strftime("%H:%M")
    
    if query.data == "statut":
        await query.edit_message_text(f"Bot actif ✅ | Dernière vérification : {hour}")
    elif query.data == "contact":
        await query.edit_message_text("Contacts:\n\nWhatsApp: XXXXXXX\nTelegram: xxxxxxxx")

      

            
async def get_name(update,context):
    context.user_data["nom"]=update.message.text
    await update.message.reply_text("Quel prestation cherchez-vous à avoir auprès de notre structure?")
    return SERVICE
        
async def get_service(update,context):
    context.user_data["service"]=update.message.text
    await update.message.reply_text("Quel est le budget prévu pour ce projet?")
    return BUDGET
        
async def get_budget(update,context):
    name= context.user_data["nom"]
    service= context.user_data["service"]
    budget=update.message.text
        
    await update.message.reply_text(f"Nom: {name} | Prestation voulue: {service} | Budget prévu: {budget}")
    return ConversationHandler.END
        
conv_handler=ConversationHandler(
            entry_points=[CallbackQueryHandler(button_click, pattern="^devis$")],
            states={
                NOM:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_name)],
                SERVICE:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_service)],
                BUDGET:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_budget)],
            },
            fallbacks=[],
            per_message=False
        )

app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(conv_handler)
app.add_handler(CommandHandler("start",menu))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,response))
app.add_handler(CallbackQueryHandler(button_statut_contact, pattern="^(statut|contact)$"))   
app.run_polling()