import os
from flask import Flask, send_from_directory
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes
from threading import Thread

# --- Flask Server ለዌብ ገጹ ---
app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

def run_flask():
    app.run(host='0.0.0.0', port=8080)

# --- Telegram Bot ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # 'YOUR_URL' የሚለው ቦታ ላይ ሪፕሌት የሚሰጥህን URL ማስገባት አለብህ
    web_app_url = "https://your-replit-project-name.repl.co" 
    
    keyboard = [
        [InlineKeyboardButton("ሉዶ ተጫወት 🎮", web_app=WebAppInfo(url=web_app_url))]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "እንኳን ወደ ሉዶ ሚኒ አፕ መጡ! ለመጫወት ከታች ያለውን ቁልፍ ይጫኑ።",
        reply_markup=reply_markup
    )

def main():
    # Flaskን በሌላ Thread ማስጀመር
    Thread(target=run_flask).start()
    
    # ቦቱን ማስጀመር
    TOKEN = "YOUR_BOT_TOKEN"
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling()

if __name__ == '__main__':
    main()