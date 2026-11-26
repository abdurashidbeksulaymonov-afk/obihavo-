import os

# .env faylini avtomatik yuklash funksiyasi
def load_dotenv_file():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(current_dir, ".env"),
        os.path.join(current_dir, "..", ".env")
    ]
    for env_path in candidates:
        if os.path.exists(env_path):
            try:
                with open(env_path, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and "=" in line:
                            key, val = line.split("=", 1)
                            key = key.strip()
                            val = val.strip().strip('"').strip("'")
                            os.environ.setdefault(key, val)
                break
            except Exception:
                pass

load_dotenv_file()

# 1. Telegram Bot Token (GitHub Secrets, Environment yoki .env faylidan olinadi)
BOT_TOKEN = os.getenv("HUNARMAND_BOT_TOKEN") or os.getenv("BOT_TOKEN", "")

# 2. Hunarmand yoki Ustaxona egasining Telegram Chat ID raqami
# Buyurtmalar o'zbek tiliga tarjima qilinib shu Chat ID ga yuboriladi
ARTISAN_CHAT_ID = int(os.getenv("ARTISAN_CHAT_ID", "0"))

# 3. Telegram bot usernamesi (boshi @ siz)
BOT_USERNAME = os.getenv("BOT_USERNAME", "hunarmant_bot")

# 4. Google Gemini API Key (ixtiyoriy, sun'iy intellekt tahlili uchun)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or ""

# 5. Valyuta kurslari (so'm asosida)
EXCHANGE_RATES = {
    "UZS": 1.0,
    "USD": 12850.0,
    "RUB": 140.0
}

# 6. Vitrina veb-sayt havolasi (Vercel, GitHub Pages yoki lokal)
WEB_VITRINA_URL = os.getenv("WEB_VITRINA_URL", "https://shahrixon-hunarmand.vercel.app")
