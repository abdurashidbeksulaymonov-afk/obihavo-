import re
import json
import httpx
from config import GEMINI_API_KEY, EXCHANGE_RATES

SYSTEM_PROMPT = """
Siz — Andijon viloyati (Shahrixon pichoqlari, mahalliy yog'och o'ymakorlik mebellari, Andijon iroqi do'ppilari) hunarmandlarining xalqaro AI sotuvchisi va tarjimonisiz.
Qoidalaringiz:
1. Xaridor rus tilida gapirsa - sof va muloyim rus tilida javob bering.
2. Xaridor ingliz tilida gapirsa - mehmondo'st va professional ingliz tilida javob bering.
3. Xaridor o'zbek tilida gapirsa - andijoncha samimiyat bilan javob bering.
4. Mahsulotlar:
   - Shahrixon pichog'i "Damashq po'lati" (350,000 - 1,200,000 UZS / $30-$100 / 3,000-9,000 RUB). Kiyik shoxi dasta, tabiiy charm g'ilof.
   - Oshxona to'plami (3 talik pichoq) (450,000 UZS / $35 / 3,500 RUB).
   - O'ymakor naqshli Xontaxta (chinor/yong'oq) (1,800,000 UZS / $140 / 13,000 RUB).
   - Andijon Iroqi va Chust do'ppilari (150,000 - 400,000 UZS / $12-$30 / 1,200-3,000 RUB).
5. Xaridor sotib olishni xohlasa (yoki manzil, telefon bersa), barcha ma'lumotlarni yig'ing va oxirida hunarmand uchun maxsus o'zbekcha blok hosil qiling:
ORDER_CARD_START
Xaridor: [Ism]
Telefon/Telegram: [Aloqa]
Manzil: [Mamlakat, shahar, manzil]
Mahsulot: [Mahsulot nomi]
Soni: [Nechtaligi]
Narx: [Kelishilgan narx]
Maxsus talab (Gravirovka): [Pichoqqa yoziladigan ism yoki boshqa talab]
Muloqot tili: [Ruscha / Inglizcha / O'zbekcha]
ORDER_CARD_END
"""

def detect_language(text: str) -> str:
    """Matn qaysi tilda ekanligini aniq tekshirish (ru, en, uz)."""
    text_lower = text.lower()
    
    # Kirill harflari ko'p bo'lsa - ruscha
    cyrillic_chars = len(re.findall(r'[а-яё]', text_lower))
    if cyrillic_chars > 3:
        return "ru"
    
    # O'zbekcha so'zlar
    uz_words = [r'\bassalomu\b', r'\bsalom\b', r'\bnarxi\b', r'\bqancha\b', r'\bpichoq\b', r'\bdasta\b', 
                r'\byetkazib\b', r'\bqayerda\b', r'\bshahrixon\b', r'\bzakaz\b', r'\bbuyurtma\b', 
                r'\bberasizlarmi\b', r'\bkerak\b', r'\btoshkent\b', r'\bandijon\b', r'\bmebel\b', r'\bxontaxta\b']
    for pattern in uz_words:
        if re.search(pattern, text_lower):
            return "uz"
            
    # Inglizcha so'zlar (so'z chegarasi \b bilan)
    en_words = [r'\bhello\b', r'\bhi\b', r'\bknife\b', r'\bknives\b', r'\bprice\b', r'\bshipping\b', 
                r'\bbuy\b', r'\border\b', r'\bcost\b', r'\bhow much\b', r'\bdelivery\b', r'\bwood\b', 
                r'\bhat\b', r'\bcap\b', r'\brussia\b', r'\busa\b', r'\bsend\b', r'\bwant\b']
    for pattern in en_words:
        if re.search(pattern, text_lower):
            return "en"
        
    return "uz"

async def call_gemini(user_message: str, chat_history: list = None) -> str:
    """Gemini API orqali javob olish."""
    if not GEMINI_API_KEY:
        return None
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    
    contents = []
    # System instruction
    contents.append({
        "role": "user",
        "parts": [{"text": f"Instruction for your role:\n{SYSTEM_PROMPT}"}]
    })
    contents.append({
        "role": "model",
        "parts": [{"text": "Tushundim. Men Shahrixon va Andijon hunarmandlarining ko'p tilli AI sotuvchisi sifatida professional xizmat ko'rsataman."}]
    })
    
    if chat_history:
        for msg in chat_history[-6:]:
            contents.append(msg)
            
    contents.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })
    
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.post(url, json={"contents": contents})
            if resp.status_code == 200:
                data = resp.json()
                return data["candidates"][0]["content"]["parts"][0]["text"]
            else:
                return None
    except Exception:
        return None

def fallback_sales_ai(user_message: str, lang: str) -> str:
    """API kaliti bo'lmaganda yoki tarmoq uzilganda ishlovchi intellektual sotuvchi javoblari."""
    msg = user_message.lower()
    
    # 1. Buyurtma berish yoki ma'lumot kiritish holati
    has_contact = bool(re.search(r'(\+?\d{9,13}|@\w+|город|г\.|street|st\.|shahar|viloyat)', msg))
    wants_to_buy = any(w in msg for w in ["заказать", "купить", "беру", "order", "buy", "purchase", "olaman", "buyurtma", "sotib"])
    
    if wants_to_buy or has_contact:
        if lang == "ru":
            return (
                "Превосходный выбор! Чтобы наш мастер в Шахрихане немедленно подготовил ваше изделие "
                "и аккуратно упаковал его в чехол из натуральной кожи, пожалуйста, уточните:\n\n"
                "1. Ваше Имя и Фамилию\n"
                "2. Номер телефона или WhatsApp/Telegram\n"
                "3. Точный город и адрес доставки (доставляем через СДЭК и Почту России за 5-7 дней)\n"
                "4. Желаете ли бесплатную лазерную гравировку имени/пожелания на клинке?\n\n"
                "Как только напишете эти данные, я мгновенно передам готовую заявку мастеру на узбекском языке!"
            )
        elif lang == "en":
            return (
                "Excellent choice! To allow our master craftsman in Shahrikhan to handcraft and prepare your order, "
                "please share:\n\n"
                "1. Your Full Name\n"
                "2. Phone number / WhatsApp contact\n"
                "3. Shipping destination (Country, City, Postal Code)\n"
                "4. Would you like custom engraving on the blade (name, dedication)?\n\n"
                "We ship worldwide via DHL and FedEx (7-10 days express). Once provided, I will send the structured order directly to the artisan!"
            )
        else:
            return (
                "Ajoyib tanlov! Shahrixonlik usta buyurtmangizni darhol tayyorlashni boshlashi uchun "
                "quyidagi ma'lumotlarni yuboring:\n\n"
                "1. Ism-familiyangiz\n"
                "2. Telefon raqamingiz\n"
                "3. Yetkazib berish manzili (shahar, tuman, ko'cha)\n"
                "4. Pichoq tig'iga esdalik yozuvi (ism, tilak) yozilsinmi?\n\n"
                "Ma'lumotlarni yozishingiz bilan buyurtma ustaxonaga uzatiladi!"
            )

    # 2. Pichoqlar haqida so'rov
    if any(w in msg for w in ["нож", "шахрихан", "клинок", "дамаск", "сталь", "knife", "blade", "damascus", "steel", "pichoq", "damashq"]):
        if lang == "ru":
            return (
                "🗡 **Шахриханские ножи ручной работы:**\n\n"
                "• **Клинок из Дамасской стали (300+ слоёв):** Превосходная острота, рисунок «птичий глаз», долго держит заточку. Рукоять: рог горного козла/оленя. Цена: от 650,000 UZS (около 4,600 руб / $50).\n"
                "• **Нержавеющая кованая сталь 95Х18:** Идеальна для кухни, разделки мяса и плова, не ржавеет. Цена: 350,000 UZS (около 2,500 руб / $28).\n"
                "• **В комплекте:** Ножны из натуральной тиснёной кожи + сертификат аутентичности.\n\n"
                "📦 Доставка в Москву, СПб и регионы РФ — курьерской службой СДЭК до двери!\n"
                "Какой вариант ножа вас больше всего интересует?"
            )
        elif lang == "en":
            return (
                "🗡 **Authentic Shahrikhan Handcrafted Knives (Andijan):**\n\n"
                "• **Damascus Steel Blade (300+ forged folds):** Razor-sharp edge, distinct natural pattern, handle carved from mountain stag horn or walnut wood. Price: $50 - $95.\n"
                "• **Chef Pichoq (Forged Stainless 95X18):** Best for kitchen gourmet cooking, brisket, and steaks. Price: $30.\n"
                "• **Included:** Hand-tooled genuine leather sheath.\n\n"
                "✈️ Express worldwide delivery via DHL / FedEx (USA, Europe, UAE, Asia).\n"
                "Would you like to customize one with your name engraved?"
            )
        else:
            return (
                "🗡 **Shahrixonning qo'lda soxtalangan pichoqlari:**\n\n"
                "• **Damashq po'lati:** 300 qatlamli toblangan po'lat, kiyik shoxli dasta, uzoq vaqt charx talab qilmaydi. Narxi: 650,000 so'm.\n"
                "• **Oshxona go'sht pichog'i (95X18 zanglamas):** Kundalik oshxona va osh pishirish uchun ideal. Narxi: 350,000 so'm.\n"
                "• Barcha pichoqlarga tabiiy charm g'ilof qo'shib beriladi.\n\n"
                "O'zbekiston bo'ylab 1 kunda BTS pochta orqali yetkazib beramiz!"
            )

    # 3. Mebel yoki yog'och buyumlar
    if any(w in msg for w in ["мебель", "стол", "дерево", "хан-тахта", "furniture", "table", "wood", "carving", "mebel", "xontaxta", "yog'och"]):
        if lang == "ru":
            return (
                "🪵 **Андижанская резная мебель и изделия из дерева:**\n\n"
                "• **Традиционный стол «Хонтахта»:** Изготовлен из векового горного ореха или чинары, с глубокой ручной резьбой («паргори»).\n"
                "• **Резные шкатулки и колыбели («Бешик»):** 100% экологически чистые материалы, покрытые пчелиным воском.\n\n"
                "Срок службы — свыше 70 лет. Надежная транспортировочная упаковка в деревянных ящиках. Желаете посмотреть каталог размеров?"
            )
        elif lang == "en":
            return (
                "🪵 **Andijan Hand-Carved Wooden Heritage:**\n\n"
                "• **Traditional Tea Table ('Khontakhta'):** Hand-carved from solid Persian walnut or plane tree wood with ornamental Islimi motifs.\n"
                "• **Jewelry chests and Bookstands ('Lavh'):** Masterfully joined without a single nail.\n\n"
                "Safely packed in specialized wooden export crates for worldwide shipping. Would you like specific measurements?"
            )
        else:
            return (
                "🪵 **Andijon milliy yog'och o'ymakorligi:**\n\n"
                "• **Naqshinkor Xontaxta:** Asriy yong'oq va chinor yog'ochidan tayyorlangan, Islimiy va Pargori naqshlari bilan bezatilgan.\n"
                "• **Beshik va zargarlik sandiqlari:** 100% tabiiy va ekologik toza.\n\n"
                "Buyurtma asosida o'lchamlaringizga moslab yasab beramiz!"
            )

    # 4. Do'ppilar
    if any(w in msg for w in ["тюбетейка", "доппи", "шляпа", "skullcap", "cap", "hat", "do'ppi", "doppi", "iroqi"]):
        if lang == "ru":
            return (
                "✨ **Андижанские и Чустские тюбетейки ручной работы:**\n\n"
                "• **Ироки дуппи (Андижан):** Вышита шелковой нитью плотным крестиком, яркие национальные узоры.\n"
                "• **Чустская мужская дуппи:** Классический узор «Калампир» (перчик) и белые миндалевидные мотивы на черном сатине.\n\n"
                "Цена: от 180,000 UZS (1,300 руб / $15). Прекрасный подарок себе или близким!"
            )
        elif lang == "en":
            return (
                "✨ **Handmade Uzbek Skullcaps ('Do'ppi'):**\n\n"
                "• **Andijan 'Iroqi' Style:** Vibrant silk micro-embroidery representing blooming gardens.\n"
                "• **Chust Classic:** Iconic black & white almond/pepper motifs signifying protection and peace.\n\n"
                "Price: $15 - $35 with express worldwide shipping."
            )
        else:
            return (
                "✨ **Andijon Iroqi va Chust do'ppilari:**\n\n"
                "• Ipak iplar bilan 100% qo'lda tikilgan.\n"
                "• Narxi: 150,000 so'mdan 400,000 so'mgacha.\n"
                "Qaysi o'lcham va nusxadagisi kerak?"
            )

    # Standart xush kelibsiz / General greeting
    if lang == "ru":
        return (
            "Здравствуйте! 👋 Добро пожаловать в официальный шоурум потомственных мастеров Андижана и Шахрихана.\n\n"
            "Я ваш персональный AI-консультант. Могу рассказать о наших знаменитых:\n"
            "1. 🗡 **Шахриханских ножах** (Дамасская сталь, рукоять из рога, индивидуальная гравировка)\n"
            "2. 🪵 **Резной национальной мебели** (Хонтахта, шкатулки из горного ореха)\n"
            "3. ✨ **Шёлковых тюбетейках и халатах**\n\n"
            "Доставляем по всему Узбекистану, в Россию (СДЭК) и по всему миру (DHL/FedEx).\n"
            "Чем могу вам помочь?"
        )
    elif lang == "en":
        return (
            "Hello and warm greetings! 👋 Welcome to the authentic artisan gallery of Shahrikhan & Andijan, Uzbekistan.\n\n"
            "I am your personal multilingual AI shopping concierge. We specialize in:\n"
            "1. 🗡 **Legendary Shahrikhan Knives** (Damascus steel, horn handles, custom engraving)\n"
            "2. 🪵 **Hand-Carved Walnut Heritage Furniture** (Khontakhta tables, bespoke woodwork)\n"
            "3. ✨ **Hand-Embroidered Silk 'Do'ppi' Skullcaps**\n\n"
            "We provide safe worldwide delivery to over 40 countries via DHL & FedEx.\n"
            "How can I assist your discovery today?"
        )
    else:
        return (
            "Assalomu alaykum! Shahrixon va Andijon hunarmandlarining virtual vitrinasiga xush kelibsiz! 👋\n\n"
            "Biz sizga quyidagi saralangan milliy mahsulotlarni taklif qilamiz:\n"
            "1. 🗡 **Shahrixon pichoqlari** (Damashq po'lati, shox dasta, esdalik yozuvi bilan)\n"
            "2. 🪵 **O'ymakor mebel va xontaxtalar** (Asriy yong'oq va chinor yog'ochidan)\n"
            "3. ✨ **Iroqi va Chust do'ppilari**\n\n"
            "O'zbekiston bo'ylab 1 kunda yetkazib beramiz, xorijga esa CDEK va DHL orqali yuboramiz.\n"
            "Qaysi mahsulot haqida ma'lumot olishni istaysiz?"
        )

def extract_order_details(ai_text: str, user_text: str) -> dict:
    """Xaridor va AI yozishmalaridan buyurtma ma'lumotlarini ajratib olish."""
    order = {
        "is_order": False,
        "customer_name": "Noma'lum xaridor",
        "contact": "",
        "address": "Manzil kiritilmadi",
        "product": "Shahrixon pichog'i",
        "quantity": "1 dona",
        "price": "Kelishuv asosida",
        "notes": "-",
        "language": "Ruscha / Inglizcha"
    }
    
    # Check if text contains structured order tag
    if "ORDER_CARD_START" in ai_text:
        order["is_order"] = True
        card_content = ai_text.split("ORDER_CARD_START")[1].split("ORDER_CARD_END")[0]
        for line in card_content.strip().split("\n"):
            if ":" in line:
                k, v = line.split(":", 1)
                k = k.strip().lower()
                v = v.strip()
                if "xaridor" in k or "клиент" in k or "customer" in k:
                    order["customer_name"] = v
                elif "telefon" in k or "aloqa" in k or "phone" in k:
                    order["contact"] = v
                elif "manzil" in k or "address" in k or "город" in k:
                    order["address"] = v
                elif "mahsulot" in k or "product" in k:
                    order["product"] = v
                elif "soni" in k or "qty" in k:
                    order["quantity"] = v
                elif "narx" in k or "price" in k:
                    order["price"] = v
                elif "talab" in k or "gravirovka" in k or "note" in k:
                    order["notes"] = v
                elif "til" in k or "lang" in k:
                    order["language"] = v
        return order
        
    # Heuristic detection if user explicitly provides contacts and addresses
    combined = (user_text + " " + ai_text).lower()
    phone_match = re.search(r'(\+?\d[\d\s\-\(\)]{8,15}\d)', user_text)
    telegram_match = re.search(r'(@[a-zA-Z0-9_]{4,32})', user_text)
    
    if phone_match or telegram_match:
        order["is_order"] = True
        order["contact"] = phone_match.group(0) if phone_match else telegram_match.group(0)
        
        # detect product
        if any(w in combined for w in ["дамаск", "дамасск", "damascus", "damashq"]):
            order["product"] = "Shahrixon pichog'i (Damashq po'lati, shox dasta)"
            order["price"] = "650,000 UZS / ~4,600 RUB / ~$50"
        elif any(w in combined for w in ["стол", "table", "xontaxta", "мебель", "mebel", "furniture"]):
            order["product"] = "O'ymakor naqshli Xontaxta (Yong'oq yog'ochi)"
            order["price"] = "1,800,000 UZS / ~13,000 RUB / ~$140"
        elif any(w in combined for w in ["тюбетейка", "do'ppi", "doppi", "cap", "iroqi"]):
            order["product"] = "Andijon Iroqi do'ppisi"
            order["price"] = "250,000 UZS / ~1,800 RUB / ~$20"
        else:
            order["product"] = "Shahrixon pichog'i (Oshxona to'plami)"
            order["price"] = "350,000 UZS"

        # detect city/address
        cities = {
            "москв": "Moskva, Rossiya",
            "петербург": "Sankt-Peterburg, Rossiya",
            "спб": "Sankt-Peterburg, Rossiya",
            "казан": "Qozon, Rossiya",
            "london": "London, Buyuk Britaniya",
            "new york": "Nyu-York, AQSh",
            "dubai": "Dubay, BAA",
            "toshkent": "Toshkent shahri",
            "chilonzor": "Toshkent, Chilonzor tumani",
            "samarqand": "Samarqand viloyati",
            "andijon": "Andijon viloyati",
            "shahrixon": "Andijon, Shahrixon tumani"
        }
        for c, full_c in cities.items():
            if c in combined:
                order["address"] = full_c
                break

        if order["address"] == "Manzil kiritilmadi":
            order["address"] = user_text[:80]

        # language
        lang = detect_language(user_text)
        order["language"] = "Ruscha" if lang == "ru" else ("Inglizcha" if lang == "en" else "O'zbekcha")
        order["customer_name"] = "Hurmatli Mijoz"
        order["notes"] = "Tig'ga esdalik yozuvi so'ralgan (mijoz bilan tasdiqlash lozim)"

    return order

def format_artisan_order_card(order: dict) -> str:
    """Hunarmandga O'zbek tilida tayyorlab beriladigan toza buyurtma xabari."""
    return f"""
🔔 <b>YANGI XALQARO BUYURTMA QABUL QILINDI!</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👤 <b>Xaridor:</b> {order['customer_name']}
📞 <b>Aloqa:</b> <code>{order['contact']}</code>
🌍 <b>Yetkazib berish manzili:</b> {order['address']}
🗡 <b>Mahsulot:</b> <b>{order['product']}</b>
🔢 <b>Miqdori:</b> {order['quantity']}
💰 <b>Hisoblangan narx:</b> {order['price']}
✍️ <b>Maxsus talab / Yozuv:</b> {order['notes']}
🌐 <b>Mijoz bilan muloqot tili:</b> {order['language']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 <i>AI Sotuvchi mijoz bilan barcha tafsilotlarni uning tilida kelishdi. Iltimos, buyurtmani qadoqlashga tayyorlang!</i>
"""
