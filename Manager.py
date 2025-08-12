import asyncio
from telegram import Bot
import schedule
import time

TOKEN = '8455664832:AAFqFMdH_ncmarHFs4pqIrqd8KsRkJ_qO9o'
CHAT_ID = '6584460232'

bot = Bot(token=TOKEN)

async def send_reminder():
    await bot.send_message(chat_id=CHAT_ID, text="استيقظ Abood حان وقت العمل!☺️")

def job():
    asyncio.run(send_reminder())


schedule.every().day.at("09:00").do(job)

while True:
    schedule.run_pending()
    time.sleep(1)
