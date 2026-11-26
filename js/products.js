const PRODUCTS = [
    {
        id: "knife_damascus",
        category: "knives",
        name: {
            uz: "Shahrixon «Damashq Sulton» Pichoq",
            ru: "Шахриханский нож «Дамаск Султан»",
            en: "Shahrikhan 'Damascus Sultan' Knife"
        },
        artisan: {
            uz: "Usto Baxtiyor (Shahrixon)",
            ru: "Усто Бахтиёр (Шахрихан)",
            en: "Master Bakhtiyor (Shahrikhan)"
        },
        desc: {
            uz: "320 qatlamli toblangan Damashq po'lati. Kiyik shoxi dasta, jez gardish va tabiiy charm g'ilof. O'ta o'tkir va uzoq vaqt charx talab qilmaydi.",
            ru: "320 слоёв кованой Дамасской стали. Рукоять из натурального рога оленя с латунной вставкой. Ножны из натуральной кожи. Бритвенная острота.",
            en: "320-layer forged Damascus steel. Handle crafted from natural deer stag horn with brass bolster. Includes genuine leather sheath. Razor-sharp."
        },
        specs: {
            uz: ["Tig' uzunligi: 17.5 sm", "Po'lat: Damashq (HRC 60-62)", "Dasta: Kiyik shoxi", "G'ilof: Tabiiy charm"],
            ru: ["Длина клинка: 17.5 см", "Сталь: Дамаск (HRC 60-62)", "Рукоять: Рог оленя", "Ножны: Натуральная кожа"],
            en: ["Blade length: 17.5 cm", "Steel: Damascus (HRC 60-62)", "Handle: Stag horn", "Sheath: Genuine leather"]
        },
        priceUZS: 650000,
        badge: {
            uz: "Xit sotuv",
            ru: "Хит продаж",
            en: "Bestseller"
        },
        image: "https://images.unsplash.com/photo-1593618998160-e34014e67546?auto=format&fit=crop&w=800&q=80"
    },
    {
        id: "knife_kitchen_pro",
        category: "knives",
        name: {
            uz: "Oshxona Usta To'plami (3 talik)",
            ru: "Поварской набор «Мастер-Плов» (3 ножа)",
            en: "Chef Master Set (3 Knives for Brisket & Pilaf)"
        },
        artisan: {
            uz: "Usto Sobirjon (Shahrixon)",
            ru: "Усто Собирджон (Шахрихан)",
            en: "Master Sobirjon (Shahrikhan)"
        },
        desc: {
            uz: "Zanglamas soxta po'lat 95X18. Katta go'sht pichog'i, sabzavot pichog'i va nozik charx pichog'i. Ebonit va qora yong'oq dasta.",
            ru: "Кованая нержавеющая сталь 95Х18. Большой нож для мяса, шинковочный нож и универсальный. Не требует сложного ухода.",
            en: "Forged stainless 95X18 steel. Big meat chopper, vegetable slicer, and utility knife. Moisture-resistant walnut and ebonite handle."
        },
        specs: {
            uz: ["Tig': 95X18 Zanglamas", "To'plam: 3 dona pichoq", "Dasta: Qora yong'oq", "Kafolat: 5 yil"],
            ru: ["Клинок: 95Х18 Нержавеющая", "Комплект: 3 ножа", "Рукоять: Чёрный орех", "Гарантия: 5 лет"],
            en: ["Steel: 95X18 Stainless", "Set: 3 Knives", "Handle: Black walnut", "Warranty: 5 years"]
        },
        priceUZS: 480000,
        badge: {
            uz: "Oshxona uchun",
            ru: "Для кухни",
            en: "Kitchen Choice"
        },
        image: "https://images.unsplash.com/photo-1589256469067-ea99122bbdc4?auto=format&fit=crop&w=800&q=80"
    },
    {
        id: "mebel_xontaxta",
        category: "furniture",
        name: {
            uz: "Naqshinkor Asriy Xontaxta",
            ru: "Национальный резной стол «Хонтахта»",
            en: "Hand-Carved Heritage 'Khontakhta' Table"
        },
        artisan: {
            uz: "Usto Muzaffar (Andijon)",
            ru: "Усто Музаффар (Андижан)",
            en: "Master Muzaffar (Andijan)"
        },
        desc: {
            uz: "Asriy tog' yong'og'i yog'ochidan tayyorlangan 6 kishilik naqshinkor xontaxta. 'Islimiy' va 'Pargori' chuqur qo'l o'ymakorligi. Asal mumi bilan silliqlangan.",
            ru: "Изготовлен из массива векового горного ореха на 6 персон. Глубокая традиционная резьба «Ислими» и «Паргори». Отделка натуральным пчелиным воском.",
            en: "Carved from solid mountain walnut timber for 6 persons. Deep traditional Islimi geometric arabesque patterns. Finished with organic beeswax."
        },
        specs: {
            uz: ["Diametr: 105 sm", "Balandligi: 35 sm", "Material: Tog' yong'og'i", "Xizmat muddati: 70+ yil"],
            ru: ["Диаметр: 105 см", "Высота: 35 см", "Массив: Горный орех", "Срок службы: 70+ лет"],
            en: ["Diameter: 105 cm", "Height: 35 cm", "Material: Mountain Walnut", "Durability: 70+ years"]
        },
        priceUZS: 1850000,
        badge: {
            uz: "Eksklyuziv",
            ru: "Эксклюзив",
            en: "Exclusive"
        },
        image: "https://images.unsplash.com/photo-1538688525198-9b88f6f53126?auto=format&fit=crop&w=800&q=80"
    },
    {
        id: "mebel_sandiq",
        category: "furniture",
        name: {
            uz: "Zargarlik va Hujjat Sandig'i",
            ru: "Резная шкатулка-сундучок для украшений",
            en: "Artisan Carved Keepsake & Jewelry Chest"
        },
        artisan: {
            uz: "Usto Odilbek (Asaka)",
            ru: "Усто Одилбек (Асака)",
            en: "Master Odilbek (Asaka)"
        },
        desc: {
            uz: "Chinor va yong'oq yog'ochidan yasalgan qadimiy uslubdagi sandiqcha. Ichki qismi qizil baxmal bilan qoplangan, maxfiy qulf mexanizmi mavjud.",
            ru: "Шкатулка из чинары и ореха в старинном восточном стиле. Внутри выстлана бархатом, оснащена скрытым винтажным замком.",
            en: "Handmade from plane wood and walnut in ancient Silk Road style. Lined with royal velvet and built with a concealed brass mechanism."
        },
        specs: {
            uz: ["O'lchami: 32x22x18 sm", "Material: Chinor va Jez", "Ichki astar: Qizil baxmal", "Mexanizm: Maxfiy qulf"],
            ru: ["Размер: 32х22х18 см", "Материал: Чинара и латунь", "Внутри: Алый бархат", "Замок: Секретный"],
            en: ["Dimensions: 32x22x18 cm", "Wood: Plane & Brass", "Lining: Crimson velvet", "Lock: Concealed brass"]
        },
        priceUZS: 320000,
        badge: {
            uz: "Sovg'abop",
            ru: "Подарок",
            en: "Gift Idea"
        },
        image: "https://images.unsplash.com/photo-1544816155-12df9643f363?auto=format&fit=crop&w=800&q=80"
    },
    {
        id: "doppi_iroqi",
        category: "caps",
        name: {
            uz: "Andijon «Iroqi» Shohi Do'ppi",
            ru: "Андижанская шёлковая тюбетейка «Ироки»",
            en: "Andijan 'Iroqi' Fine Silk Hand-Embroidered Cap"
        },
        artisan: {
            uz: "Mohichehra aya (Marhamat)",
            ru: "Мастерица Мохичехра (Мархамат)",
            en: "Master Artisan Mohichehra (Marhamat)"
        },
        desc: {
            uz: "100% tabiiy ipak iplar bilan mikro-iroqi (mayda xoch) uslubida 2 oy davomida qo'lda tikilgan. Milliy bayramlar va to'ylar uchun eng qadrli sovg'a.",
            ru: "Вышита вручную микрокрестиком из 100% натурального шёлка в течение 2 месяцев. Праздничный традиционный головной убор.",
            en: "100% pure silk micro-cross embroidered completely by hand over two months. Treasured ceremonial headdress from the Fergana Valley."
        },
        specs: {
            uz: ["Tikilish turi: 100% qo'l mehnati", "Iplar: Tabiiy Marg'ilon ipagi", "O'lchami: 56-60", "Tayyorlanish vaqti: 60 kun"],
            ru: ["Тип: 100% ручная вышивка", "Нити: Маргиланский шёлк", "Размер: 56-60", "Срок работы: 60 дней"],
            en: ["Craft: 100% Handmade", "Threads: Margilan raw silk", "Sizes: 56-60 cm", "Crafting: 60 days"]
        },
        priceUZS: 280000,
        badge: {
            uz: "Qo'l mehnati",
            ru: "Ручная работа",
            en: "Handmade"
        },
        image: "https://images.unsplash.com/photo-1576566588028-4147f3842f27?auto=format&fit=crop&w=800&q=80"
    },
    {
        id: "doppi_chust",
        category: "caps",
        name: {
            uz: "Klassik «Qalampir Nusxa» Do'ppi",
            ru: "Классическая тюбетейка «Калампир»",
            en: "Classic 'Pepper Motif' Silk Skullcap"
        },
        artisan: {
            uz: "Nodiraxon usta (Shahrixon)",
            ru: "Мастерица Нодирахон (Шахрихан)",
            en: "Master Nodirakhon (Shahrikhan)"
        },
        desc: {
            uz: "Qora baxmal ustida oq ipak bilan tikilgan 4 dona qalampir va bodom naqshlari. Qadimiy himoya va ezgulik ramzi.",
            ru: "Черный бархат с контрастной белой шёлковой вышивкой перчиков (символ оберега) и миндаля (символ изобилия).",
            en: "Deep black velvet with fine white silk embroidery. The 4 peppers symbolize warding off harm, while almond motifs signify prosperity."
        },
        specs: {
            uz: ["Mato: Qora paxta baxmal", "Naqsh: 4 tomonlama qalampir", "Ichki qismi: Tabiiy paxta", "O'lchamlari: Barcha o'lchamlar"],
            ru: ["Ткань: Чёрный хлопковый бархат", "Узор: 4 оберегающих перца", "Подклад: Хлопок", "Размеры: Все размеры"],
            en: ["Fabric: Black cotton velvet", "Design: 4 sacred peppers", "Lining: Pure cotton", "Sizes: Universal fitted"]
        },
        priceUZS: 150000,
        badge: {
            uz: "An'anaviy",
            ru: "Классика",
            en: "Heritage"
        },
        image: "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?auto=format&fit=crop&w=800&q=80"
    }
];

const CURRENCIES = {
    UZS: { symbol: "so'm", rate: 1.0, decimals: 0 },
    RUB: { symbol: "₽", rate: 140.0, decimals: 0 },
    USD: { symbol: "$", rate: 12850.0, decimals: 1 }
};
