import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    await update.message.reply_text(
        f"ሰላም {user.first_name}! ወደ ኮንከር (Conquer) ቦት እንኳን በደህና መጡ።\n"
        "አዲስ ጨዋታ ለመጀመር /newgame ይጠቀሙ ወይም /help ይላኩ።"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "/start - መግቢያ\n"
        "/newgame - አዲስ የኮንከር ጨዋታ ክፍል (በቅርቡ ይታከላል)\n"
        "/help - እገዛ"
    )

async def new_game(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "የኮንከር ጨዋታ ክፍል ዝግጅት ላይ ነው። ተጫዋቾችን ማሰባሰብ እና ካርድ ማከፋፈል ቀጣይ ይታከላል።"
    )

def main() -> None:
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN አልተቀመጠም።")

    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("newgame", new_game))

    app.run_polling()

if __name__ == "__main__":
    main()
