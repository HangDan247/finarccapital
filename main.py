from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8971158347:AAEIV6g21tDjMzFi5gQYvpPqbxjXTzEIasI"          # Will be replaced by Environment Variable
YOUR_USER_ID = 1590800742           # Will be replaced by Environment Variable

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Hello! I'm FinarcCapital Bot.\nSend me any message.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text or "Non-text message"
    
    if user.id == YOUR_USER_ID:
        await update.message.reply_text(f"👑 Owner Message:\n{text}")
    else:
        await update.message.reply_text("✅ Message received. Thank you!")

# Main
if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot is running...")
    app.run_polling()
