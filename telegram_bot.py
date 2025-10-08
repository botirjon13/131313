import os
TOKEN=os.getenv('TELEGRAM_BOT_TOKEN')
if not TOKEN:
    print('No TELEGRAM_BOT_TOKEN set; telegram worker will exit.')
    exit(0)
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Zapchast CRM bot is alive.')
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler('start', start))
print('Starting telegram polling...')
app.run_polling()
