from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    CallbackQueryHandler,
    filters
)

# 🔑 Вставь сюда токен нового бота
TOKEN = "8576054908:AAHDlR2gFdxsr925lmPwoIXkpOp5RWIMmIw"

# Твой Telegram ID для админ-панели
ADMINS = {945988667}  # <-- твой ID

# Множество пользователей
users = set()

# -----------------------
# /start
# -----------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users.add(update.effective_user.id)

    # Кнопки соцсетей
    keyboard = [
        [
            InlineKeyboardButton("📸 Instagram", url="https://www.instagram.com/quinxray/"),
            InlineKeyboardButton("💬 Telegram", url="https://t.me/quinxray")
        ],
        [
            InlineKeyboardButton("📢 TG Channel", url="https://t.me/youngkidTG"),
            InlineKeyboardButton("▶ VK", url="https://vk.com/quinxray"),
            InlineKeyboardButton("🎮 Steam", url="https://steamcommunity.com/id/quinxray/")
        ]
    ]

    # Кнопка админ-панели только для тебя
    if update.effective_user.id in ADMINS:
        keyboard.append([InlineKeyboardButton("👑 Admin Panel", callback_data="admin_panel")])

    reply_markup = InlineKeyboardMarkup(keyboard)

    # Отправка стартовой картин ки + текста с кнопками
    await update.message.reply_photo(
        photo="https://i.pinimg.com/736x/d5/eb/52/d5eb52602879b161e9713cf0349cacf4.jpg",
        caption="<b>🔥 WASSUP bitchies 🔥</b>\n\nWelcome to Grove Street 👇",
        parse_mode="HTML",
        reply_markup=reply_markup
    )

# -----------------------
# Авто-ответ на текст
# -----------------------
async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Use /start to see my socials 👀")

# -----------------------
# Callback кнопки (только админ-панель)
# -----------------------
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # Admin Panel
    if query.data == "admin_panel":
        if query.from_user.id not in ADMINS:
            await query.edit_message_text("❌ Access denied")
            return

        text = (
            f"👑 Admin Panel\n\n"
            f"Total users: {len(users)}\n"
            f"User IDs: {users}"
        )
        await query.edit_message_text(text)

# -----------------------
# Запуск бота
# -----------------------
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
app.add_handler(CallbackQueryHandler(button_handler))

print("🔥 Bot is running...")
app.run_polling()
