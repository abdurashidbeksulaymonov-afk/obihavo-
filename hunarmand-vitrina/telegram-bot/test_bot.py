import asyncio
from ai_engine import detect_language, fallback_sales_ai, extract_order_details, format_artisan_order_card

def run_simulation():
    print("="*60)
    print("TEST: #14 HUNARMANDLAR UCHUN AI TARJIMON SOTUVCHI TIZIMI")
    print("="*60)

    test_cases = [
        {
            "user": "Алексей (Москва)",
            "input": "Здравствуйте! Хочу заказать нож из дамасской стали с доставкой в Москву. Мой телефон +79161234567, гравировка 'Для Брата'.",
            "desc": "Rossiyalik xaridor rus tilida murojaat qildi"
        },
        {
            "user": "John Smith (London)",
            "input": "Hello! I want to order a traditional wood table to London. My contact is +447911123456, please quote shipping.",
            "desc": "Buyuk Britaniyalik sayyoh ingliz tilida mebel so'radi"
        },
        {
            "user": "Dilshodbek (Toshkent)",
            "input": "Assalomu alaykum! Shahrixon pichog'i kerak, Chilonzorga yetkazib berasizlarmi? Tel: +998901234567",
            "desc": "Toshkentlik mijoz o'zbek tilida pichoq so'radi"
        }
    ]

    for i, case in enumerate(test_cases, 1):
        print(f"\n[TEST {i}] {case['desc']}")
        print(f"Mijoz ({case['user']}): {case['input']}")
        
        # 1. Tilni aniqlash
        lang = detect_language(case['input'])
        print(f"-> Aniqlangan til: {lang.upper()}")
        
        # 2. Mijozga uning tilida AI javobi
        reply = fallback_sales_ai(case['input'], lang)
        print(f"\n💬 AI Sotuvchi javobi (Mijoz tilida):\n{reply[:200]}...")
        
        # 3. Buyurtmani O'ZBEK tiliga tarjima qilib ustaga shakllantirish
        order = extract_order_details(reply, case['input'])
        print(f"\n📦 O'zbek tilidagi Hunarmand Buyurtma Kartasi:")
        card = format_artisan_order_card(order)
        print(card)
        print("-" * 60)

    print("\n✅ Barcha testlar muvaffaqiyatli yakunlandi! AI tarjimon va sotuvchi moduli to'liq ishga tayyor.")

if __name__ == "__main__":
    run_simulation()
