from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def generate_ai_text(prompt):
    output = generator(prompt, max_length=80)
    return output[0]["generated_text"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi! This is Jay Dhangars chatbot.")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    ai_reply = generate_ai_text(user_text)
    await update.message.reply_text(ai_reply)

def main():
    BOT_TOKEN = "8389730533:AAEQdjyQdZMfwWGChCVXtWoscytP6lioWN8"

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
