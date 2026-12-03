import logging
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

NAME = os.getenv("PRODUCT_NAME") or "Pegasus"
DESCRIPTION = os.getenv("PRODUCT_DESCRIPTION") or "Our software, built to save you time."
URL = os.getenv("PRODUCT_URL") or "https://github.com/liongyoung99564-beep/Pegasus"


def keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton(f"Get {NAME}", url=URL)]])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        f"Welcome to {NAME}!\n\n{DESCRIPTION}\n\nUse /about or /help to learn more.",
        reply_markup=keyboard(),
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f"{NAME}: {DESCRIPTION}", reply_markup=keyboard())


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "/start - welcome message\n/about - about the software\n/download - get the software\n/help - this list"
    )


async def download(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f"Get {NAME} here:", reply_markup=keyboard())


def main() -> None:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("download", download))
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
