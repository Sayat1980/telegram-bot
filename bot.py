from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8571072625:AAGzu6Uzt79nXosF7pqlvumotYpNb3uaAJM"

menu = ReplyKeyboardMarkup([
["📈 Instagram","🎵 TikTok"],
["📦 Мои заказы"]
], resize_keyboard=True)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Добро пожаловать в SMM Service Bot",
        reply_markup=menu
    )


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "📈 Instagram":

        keyboard = ReplyKeyboardMarkup([
        ["👥 Подписчики"],
        ["⬅ Назад"]
        ], resize_keyboard=True)

        await update.message.reply_text(
        "Выберите услугу",
        reply_markup=keyboard
        )


    elif text == "👥 Подписчики":

        await update.message.reply_text(
        "Отправьте ссылку Instagram:"
        )


    elif "instagram.com" in text:

        await update.message.reply_text(
        "Введите количество:"
        )


    elif text.isdigit():

        await update.message.reply_text(
        f"Тестовый заказ {text}\n\nОплата скоро появится"
        )


    elif text == "⬅ Назад":

        await update.message.reply_text(
        "Главное меню",
        reply_markup=menu
        )



app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(MessageHandler(filters.TEXT, message_handler))

app.run_polling()