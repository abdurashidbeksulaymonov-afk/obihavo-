# 🗡 Shahrixon & Andijon Hunarmandlari Vitrinasi + AI Sotuvchi Bot

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Ready-brightgreen)](https://pages.github.com/)
[![Telegram Bot](https://img.shields.io/badge/Telegram-@hunarmant__bot-blue?logo=telegram)](https://t.me/hunarmant_bot)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Shahrixon pichoqlari, Andijon yog‘och o‘ymakorligi va milliy do‘ppilarini xalqaro bozorga olib chiqish uchun 3 tilli (UZ / RU / EN) zamonaviy veb-vitrina hamda ko‘p tilli AI Tarjimon-Sotuvchi Telegram Bot platformasi.**

---

## 🌟 Asosiy Imkoniyatlar (Key Features)

### 1. 🌐 3 Tilli Zamonaviy Veb-Vitrina:
- **3 ta to'liq til:** 🇺🇿 O‘zbekcha, 🇷🇺 Русский, 🇬🇧 English (birgina bosish bilan butun interfeys, tavsiflar va xususiyatlar o‘zgaradi).
- **Jonli valyuta konvertori:** UZS (So‘m), RUB (₽), USD ($) bo‘yicha avtomatik narx konvertatsiyasi.
- **Mahsulotlar katalogi:**
  - Damashq po‘latidan yasalgan «Sulton» pichoqlari (320 qatlam).
  - Oshxona va oshpazlar uchun 95X18 po‘lat to‘plamlari.
  - Asriy yong‘oq va chinordan o‘yilgan milliy «Xontaxta» stollari.
  - 100% ipak iplar bilan qo‘lda tikilgan Andijon «Iroqi» va Chust do‘ppilari.
- **Interaktiv Buyurtma Modali:** Xaridor ma'lumotlarini kiritish va pichoq tig‘iga esdalik yozuvi (gravirovka) qoldirish imkoni.
- **AI Botga to'g'ridan-to'g'ri integratsiya:** Har bir mahsulotdan Telegram botga parametrli o‘tish (`https://t.me/hunarmant_bot?start=knife_damascus`).

### 2. 🤖 Ko'p Tilli AI Tarjimon Sotuvchi Telegram Boti:
- **Avtomatik tilni aniqlash:** Xaridor ruscha, inglizcha yoki o‘zbekcha yozsa, AI unga o‘sha tilda professional savdo maslahatini beradi.
- **Hunarmandga O‘zbekcha Buyurtma Kartasi:** Xaridor xorijdan turib ma’lumot qoldirsa, AI uni 100% o‘zbek tilidagi qulay kartaga aylantirib hunarmandga uzatadi.
- **Yetkazib berish integratsiyasi:** BTS, CDEK, DHL orqali yetkazib berish shartlari bo‘yicha aniq ma’lumot.

---

## 📂 Loyiha Tuzilishi (Project Structure)

```
hunarmand-vitrina/
├── index.html                  # Asosiy 3 tilli veb-vitrina sahifasi
├── vercel.json                 # Vercel bir-bosishda deploy konfiguratsiyasi
├── .gitignore                  # Git tomonidan e'tiborsiz qoldiriladigan fayllar
├── README.md                   # Loyiha hujjatlari
├── css/
│   └── style.css               # Shaxsiy stillar va animatsiyalar
├── js/
│   ├── app.js                  # Asosiy ilova mantig'i va modallar
│   ├── i18n.js                 # 3 tilli tarjimalar lug'ati (UZ, RU, EN)
│   └── products.js             # Mahsulotlar bazasi va valyuta kurslari
├── telegram-bot/
│   ├── bot.py                  # Telegram bot kodi (python-telegram-bot)
│   ├── ai_engine.py            # Sun'iy intellekt va tarjimon dvigateli
│   ├── config.py               # Bot sozlamalari
│   ├── test_bot.py             # Avtomatlashtirilgan test simulyatsiyasi
│   ├── requirements.txt        # Python kutubxonalari
│   └── .env.example            # Muhit o'zgaruvchilari namunasi
└── prompts/
    └── hunarmand_sales_prompt.md # AI Sotuvchi uchun Master System Prompt
```

---

## 🔐 Maxfiylik va Muhit O‘zgaruvchilari (Environment Variables)

Loyihangiz xavfsizligi uchun **Bot Token** va **Chat ID** to‘g‘ridan-to‘g‘ri kod ichida ochiq saqlanmaydi. Ular muhit o‘zgaruvchilari (Environment Variables) orqali olinadi.

### 1. Lokal kompyuterda ishlatish uchun:
`telegram-bot/` papkasidagi `.env.example` faylidan nusxa olib, nomini `.env` qiling va o‘z ma’lumotlaringizni yozing:
```env
HUNARMAND_BOT_TOKEN=9150587456:AAFkT3fe3sb9jSulFjHiDBF6Jq2UoT02yUc
ARTISAN_CHAT_ID=123456789
BOT_USERNAME=hunarmant_bot
```
*(Bu `.env` fayli `.gitignore` ga kiritilgan, shuning uchun GitHub'ga yuklanganda hech kimga ko‘rinmaydi va xavfsiz bo‘ladi).*

### 2. GitHub Secrets yoki Hosting (Render / Railway / Vercel):
Agar botni serverda (Render, Railway, VPS) ishga tushirsangiz, "Environment Variables" bo‘limiga quyidagi 3 ta parametrni kiritasiz:
- `HUNARMAND_BOT_TOKEN` — Telegram @BotFather bergan token
- `ARTISAN_CHAT_ID` — Buyurtmalar tushishi kerak bo‘lgan Telegram Chat ID
- `BOT_USERNAME` — Telegram bot usernamesi (boshi @ siz)

---

## 🚀 Ishga Tushirish va O‘rnatish

### 1. Veb-saytni lokal kompyuterda ochish:
Shunchaki `index.html` faylini brauzeringizda oching, yoki:
```bash
# Python orqali serverda ishga tushirish:
python -m http.server 5000
# Brauzerda ochish: http://localhost:5000
```

### 2. Telegram Botni ishga tushirish:
```bash
cd telegram-bot
pip install -r requirements.txt

# Sinov testlarini yurgizish:
python test_bot.py

# Jonli botni ishga tushirish:
python bot.py
```

---

## ☁️ Git va GitHub'ga Yuklash Yo‘riqnomasi

Ushbu repozitoriyni o‘zingizning GitHub hisobingizga yuklash uchun quyidagi buyruqlarni bajaring:

```bash
# 1. GitHubda yangi repozitoriy yarating (masalan: hunarmand-vitrina)

# 2. Terminalda ushbu papkaga kiring:
cd hunarmand-vitrina

# 3. Gitni tekshirib, asosiy tarmoqni belgilang:
git branch -M main

# 4. O'zingizning GitHub havolangizni ulang:
git remote add origin https://github.com/USERNAME/hunarmand-vitrina.git

# 5. Kodlarni GitHubga yuklang:
git push -u origin main
```

---

## 🌐 Bepul Hostingga Joylashtirish (Deploy)

### A. GitHub Pages orqali:
1. Repozitoriyni GitHub'ga yuklang.
2. GitHub'da **Settings -> Pages** bo‘limiga o‘ting.
3. **Branch** qismida `main` va `/ (root)` ni tanlang va **Save** bosing.
4. Saytingiz 1 daqiqada `https://USERNAME.github.io/hunarmand-vitrina/` manzilida ishga tushadi!

### B. Vercel orqali:
```bash
npm i -g vercel
vercel
```
Yoki [vercel.com](https://vercel.com) saytida GitHub repozitoriyangizni import qiling (hech qanday qo‘shimcha sozlash talab qilinmaydi).

---

## 📄 Litsenziya
Ushbu loyiha MIT litsenziyasi asosida taqdim etiladi. Andijon va Shahrixon hunarmandlarining eksport salohiyatini oshirish maqsadida ochiq manba kod sifatida yaratilgan.
