import os
import sys
import schedule 
import time 
import threading
import requests

from loguru import logger 
from dotenv import load_dotenv
from datetime import datetime
from telegram.ext import ApplicationBuilder


logger.remove()

load_dotenv()

TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID =os.getenv("TELEGRAM_BOT_CHAT_ID")
variables_manquantes=[]
if not TOKEN:
    variables_manquantes.append(TOKEN) 
if not CHAT_ID:
    variables_manquantes.append(CHAT_ID)
if variables_manquantes:
    erreurs=variables_manquantes
    logger.error(f"Aucun Token/ Chat_id n'a été trouvé. Voici ce qui a été trouvé {erreurs}")
    sys.exit(1)
logger.info("Token/ Chat_id trouvé")


def get_now_hour():
    
    hour=datetime.now().strftime("%H:%M")
    url=f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url,data={
        "chat_id":CHAT_ID,
        "text":f"Actualy, the time is {hour}"
    })
    
def lancer_schedule():
    schedule.every(3).minutes.do(get_now_hour)
    while True:
        schedule.run_pending()
        time.sleep(1)
        
thread=threading.Thread(target=lancer_schedule,daemon=True)
thread.start()

app=ApplicationBuilder().token(TOKEN).build()
app.run_polling()