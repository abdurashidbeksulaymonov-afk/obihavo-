import logging
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)
from config import BOT_TOKEN, ARTISAN_CHAT_ID, WEB_VITRINA_URL
from ai_engine import (
    detect_language,
    call_gemini,
    fallback_sales_ai,
    extract_order_details,
    format_artisan_order_card
)

# Logging sozlamalari
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Foydalanuvchilarning tili va xabar tarixi saqlanadigan xotira
USER_SESSIONS = {}

def get_catalog_keyboard(lang: str) -> InlineKeyboardMarkup:
    """Tilga mos katalog tugmalari."""
    if lang == "ru":
        keyboard = [
            [
                InlineKeyboardButton("🗡 Шахриханские ножи", callback_data="cat_knives"),
                InlineKeyboardButton("🪵 Резная мебель", callback_data="cat_furniture")
            ],
            [
                InlineKeyboardButton("✨ Тюбетейки и текстиль", callback_data="cat_caps"),
                InlineKeyboardButton("🌐 Открыть 3D Витрину", url=WEB_VITRINA_URL)
            ],
            [
                InlineKeyboardButton("📞 Связаться с мастером", callback_data="contact_artisan")
            ]
        ]
    elif lang == "en":
        keyboard = [
            [
                InlineKeyboardButton("🗡 Shahrikhan Knives", callback_data="cat_knives"),
                InlineKeyboardButton("🪵 Carved Furniture", callback_data="cat_furniture")
            ],
            [
                InlineKeyboardButton("✨ Silk Skullcaps", callback_data="cat_caps"),
                InlineKeyboardButton("🌐 Open Online Showcase", url=WEB_VITRINA_URL)
            ],
            [
                InlineKeyboardButton("📞 Contact Master Artisan", callback_data="contact_artisan")
            ]
        ]
    else:
        keyboard = [
            [
                InlineKeyboardButton("🗡 Shahrixon pichoqlari", callback_data="cat_knives"),
                InlineKeyboardButton("🪵 Yog'och o'ymakorligi", callback_data="cat_furniture")
            ],
            [
                InlineKeyboardButton("✨ Milliy do'ppilar", callback_data="cat_caps"),
                InlineKeyboardButton("🌐 3 Tilli Vitrinani ochish", url=WEB_VITRINA_URL)
            ],
            [
                InlineKeyboardButton("📞 Usta bilan bog'lanish", callback_data="contact_artisan")
            ]
        ]
    return InlineKeyboardMarkup(keyboard)

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start buyrug'i va Deep-link ishlovchisi."""
    user = update.effective_user
    chat_id = update.effective_chat.id
    args = context.args

    # Default tilni aniqlash
    lang = user.language_code if user.language_code in ["ru", "en", "uz"] else "ru"
    USER_SESSIONS[chat_id] = {
        "lang": lang,
        "history": [],
        "user_name": user.full_name or user.username or "Customer"
    }

    # Deep-link tekshiruvi (masalan saytdagi vitrinadan havola orqali kelsa)
    deep_link_product = args[0] if args else None

    if deep_link_product:
        if "knife" in deep_link_product:
            text = (
                f"Здравствуйте, {user.first_name}! 👋\n\n"
                f"Вы выбрали **Шахриханский нож из Дамасской стали**!\n"
                f"Я ваш персональный AI-консультант. Готов ответить на любые вопросы о закалке клинка, "
                f"материале рукояти (рога/орех), доставке в ваш город (СДЭК/DHL) или оформить заказ."
            ) if lang == "ru" else (
                f"Assalomu alaykum, {user.first_name}! 👋\n\n"
                f"Siz **Shahrixon Damashq po'lat pichog'ini** tanladingiz!\n"
                f"Men sizga mahsulot narxi, yetkazib berish va pichoq tig'iga esdalik yozuvi yozish bo'yicha yordam beraman."
            )
        else:
            text = f"Xush kelibsiz! Tanlangan mahsulot: {deep_link_product}"
    else:
        if lang == "ru":
            text = (
                f"Здравствуйте, {user.first_name}! 🇺🇿\n\n"
                f"Добро пожаловать в шоурум мастеров **Шахрихана и Андижана**!\n"
                f"Я мультиязычный AI-консультант. Могу рассказать о наших знаменитых ножах, "
                f"резной мебели и тюбетейках, рассчитать доставку и передать заказ мастеру.\n\n"
                f"Выберите категорию ниже или просто напишите мне на вашем языке:"
            )
        elif lang == "en":
            text = (
                f"Hello, {user.first_name}! 🇺🇿\n\n"
                f"Welcome to the authentic artisan gallery of **Shahrikhan & Andijan**!\n"
                f"I am your multilingual AI Sales Concierge. I can answer questions about handmade knives, "
                f"hand-carved furniture, silk skullcaps, and arrange express international shipping.\n\n"
                f"Choose a category below or ask me anything directly:"
            )
        else:
            text = (
                f"Assalomu alaykum, {user.first_name}! 🇺🇿\n\n"
                f"**Shahrixon va Andijon hunarmandlari** markaziga xush kelibsiz!\n"
                f"Men sizning ko'p tilli AI sotuvchi yordamchingizman. Xaridorlarimizga rus, ingliz "
                f"va o'zbek tillarida xizmat ko'rsataman hamda buyurtmalarni ustaga yetkazaman.\n\n"
                f"Quyidagi bo'limlardan birini tanlang yoki savolingizni yozing:"
            )

    keyboard = get_catalog_keyboard(lang)
    await update.message.reply_text(text, reply_markup=keyboard, parse_mode=ParseMode.MARKDOWN)

async def catalog_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Katalog buyrug'i."""
    chat_id = update.effective_chat.id
    session = USER_SESSIONS.get(chat_id, {"lang": "ru"})
    lang = session["lang"]
    keyboard = get_catalog_keyboard(lang)
    msg = "Mahsulotlar katalogi:" if lang == "uz" else ("Каталог изделий:" if lang == "ru" else "Product Catalog:")
    await update.message.reply_text(msg, reply_markup=keyboard)

async def handle_callback_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Tugmalar bosilganda ishlovchi funksiya."""
    query = update.callback_query
    await query.answer()
    chat_id = query.message.chat_id
    session = USER_SESSIONS.get(chat_id, {"lang": "ru"})
    lang = session["lang"]

    if query.data == "cat_knives":
        text = (
            "🗡 **Шахриханские авторские ножи:**\n\n"
            "1. **«Дамаск Султан»** — 320 слоёв кованой стали, рукоять из рога сайгака/оленя. Цена: 650,000 UZS (~$50 / 4,600 руб).\n"
            "2. **«Шеф-Плов»** — Кованая сталь 95Х18 (нержавеющая), идеальный баланс. Цена: 380,000 UZS (~$30 / 2,700 руб).\n"
            "3. **«Охотничий клык»** — Углеродистая сталь ШХ-15, кованый дол. Цена: 420,000 UZS.\n\n"
            "🎁 В комплекте: ножны из толстой натуральной кожи.\n"
            "💬 Напишите мне, какой нож вам понравился или задайте вопрос!"
        ) if lang == "ru" else (
            "🗡 **Shahrixon mualliflik pichoqlari:**\n\n"
            "1. **«Damashq Sulton»** — 320 qatlam toblangan po'lat, kiyik shoxi dasta. Narxi: 650,000 so'm.\n"
            "2. **«Oshpaz Premium»** — 95X18 zanglamas po'lat, go'sht va sabzavot uchun a'lo. Narxi: 380,000 so'm.\n"
            "3. **«Ovchi»** — SHX-15 po'lati, o'tkirligi qilt etmas. Narxi: 420,000 so'm.\n\n"
            "🎁 Qo'lda tikilgan charm g'ilof sovg'a qilinadi!\n"
            "Buyurtma berish uchun shunchaki xabar yozing!"
        )
        await query.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

    elif query.data == "cat_furniture":
        text = (
            "🪵 **Андижанская резная мебель ручной работы:**\n\n"
            "• **Национальный стол «Хонтахта»** — Диаметр 90-120 см, массив горного ореха, глубинная резьба «Паргори». Цена: от 1,800,000 UZS (~$140 / 13,000 руб).\n"
            "• **Резные шкатулки для украшений** — Ручная работа, бархатная отделка. Цена: от 250,000 UZS.\n\n"
            "📦 Надёжно упаковываем в деревянную обрешётку для международной пересылки."
        ) if lang == "ru" else (
            "🪵 **Andijon milliy yog'och o'ymakorlik mebellari:**\n\n"
            "• **Naqshinkor Xontaxta** — Diametri 90-120 sm, tog' yong'og'i yog'ochi, Islimiy naqshlar. Narxi: 1,800,000 so'mdan.\n"
            "• **Zargarlik sandiqlari** — Nafis o'ymakorlik, baxmal ichlik bilan. Narxi: 250,000 so'mdan."
        )
        await query.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

    elif query.data == "cat_caps":
        text = (
            "✨ **Традиционные тюбетейки (Дуппи):**\n\n"
            "• **Андижанская «Ироки»** — Вышита вручную шёлковыми нитями. Праздничная и нарядная. Цена: от 250,000 UZS.\n"
            "• **Чустская «Калампир»** — Классическая строгая мужская тюбетейка с перчиками-оберегами. Цена: 150,000 UZS."
        ) if lang == "ru" else (
            "✨ **Milliy do'ppilar:**\n\n"
            "• **Andijon «Iroqi» do'ppisi** — Qo'lda ipak bilan tikilgan. Narxi: 250,000 so'm.\n"
            "• **Chust «Qalampir nusxa»** — Klassik erkaklar do'ppisi. Narxi: 150,000 so'm."
        )
        await query.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

    elif query.data == "contact_artisan":
        text = (
            "👨‍🏭 **Главный мастер-координатор:** Усто Бахтиёр (Шахрихан)\n"
            "📞 Телефон / WhatsApp: +998 90 123 45 67\n"
            "📍 Мастерская: г. Шахрихан, ул. Усталар, 12\n\n"
            "Вы также можете оформить заказ прямо здесь в чате со мной!"
        ) if lang == "ru" else (
            "👨‍🏭 **Bosh usta-koordinator:** Usto Baxtiyor (Shahrixon)\n"
            "📞 Tel / Telegram: +998 90 123 45 67\n"
            "📍 Ustaxona: Shahrixon shahri, Ustalar ko'chasi, 12-uy\n\n"
            "Shuningdek, buyurtmangizni to'g'ridan-to'g'ri shu botda rasmiylashtirishingiz mumkin!"
        )
        await query.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Mijoz yozgan matnni tahlil qilish va AI orqali javob qaytarish."""
    user_text = update.message.text
    chat_id = update.effective_chat.id
    user = update.effective_user

    # Sessiyani olish yoki yaratish
    if chat_id not in USER_SESSIONS:
        detected_lang = detect_language(user_text)
        USER_SESSIONS[chat_id] = {
            "lang": detected_lang,
            "history": [],
            "user_name": user.full_name or user.username or "Mijoz"
        }
    else:
        detected_lang = detect_language(user_text)
        USER_SESSIONS[chat_id]["lang"] = detected_lang

    session = USER_SESSIONS[chat_id]
    session["history"].append({"role": "user", "parts": [{"text": user_text}]})

    # 1. AI orqali javob generatsiya qilish (Gemini yoki Smart Fallback)
    ai_reply = await call_gemini(user_text, session["history"])
    if not ai_reply:
        ai_reply = fallback_sales_ai(user_text, session["lang"])

    session["history"].append({"role": "model", "parts": [{"text": ai_reply}]})

    # Foydalanuvchiga javobni jo'natish
    await update.message.reply_text(ai_reply, parse_mode=ParseMode.MARKDOWN)

    # 2. Buyurtma ma'lumotlarini tekshirish
    order = extract_order_details(ai_reply, user_text)
    if order["is_order"]:
        # Hunarmand uchun O'zbek tilidagi chiroyli kartani tayyorlash
        artisan_card = format_artisan_order_card(order)

        # Agar ARTISAN_CHAT_ID berilgan bo'lsa, unga jo'natiladi
        target_chat = ARTISAN_CHAT_ID if ARTISAN_CHAT_ID != 0 else chat_id
        try:
            await context.bot.send_message(
                chat_id=target_chat,
                text=artisan_card,
                parse_mode=ParseMode.HTML
            )
            logger.info(f"Yangi buyurtma ustaga uzatildi: {order['product']} -> {target_chat}")
        except Exception as e:
            logger.error(f"Ustaga buyurtma yuborishda xatolik: {e}")

def main():
    """Botni ishga tushirish."""
    if not BOT_TOKEN or BOT_TOKEN in ["YOUR_TELEGRAM_BOT_TOKEN_HERE", "your_telegram_bot_token_here", ""]:
        print("\n" + "="*60)
        print("❌ DIQQAT: BOT_TOKEN topilmadi!")
        print("Telegram Bot Tokenni quyidagi usullardan biri bilan kiritishingiz mumkin:")
        print("1. .env fayliga: HUNARMAND_BOT_TOKEN=sizning_tokeningiz")
        print("2. Tizim muhitiga (Environment): set HUNARMAND_BOT_TOKEN=sizning_tokeningiz")
        print("3. GitHub Secrets yoki Hosting (Render/Railway/Vercel) parametrlarida.")
        print("="*60 + "\n")
        print("Sinov uchun test_bot.py skriptini ishga tushirishingiz mumkin!")
        return

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("catalog", catalog_command))
    application.add_handler(CallbackQueryHandler(handle_callback_query))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Hunarmand AI Sotuvchi boti ishga tushmoqda...")
    application.run_polling()

if __name__ == "__main__":
    main()
