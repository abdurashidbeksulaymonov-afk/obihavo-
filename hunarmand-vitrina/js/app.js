let currentLang = "uz";
let currentCurrency = "UZS";
let selectedProduct = null;

// ⬇️ Telegram botingiz usernamesi (boshi @ siz yoziladi):
// Masalan: const TELEGRAM_BOT_USERNAME = "sizning_botingiz";
const TELEGRAM_BOT_USERNAME = "hunarmant_bot";

function initApp() {
    // Check saved preferences
    const savedLang = localStorage.getItem("vitrina_lang");
    if (savedLang && I18N[savedLang]) {
        currentLang = savedLang;
    }
    const savedCurr = localStorage.getItem("vitrina_currency");
    if (savedCurr && CURRENCIES[savedCurr]) {
        currentCurrency = savedCurr;
    }

    // Set dropdown values
    document.getElementById("langSelect").value = currentLang;
    document.getElementById("currencySelect").value = currentCurrency;

    applyTranslations();
    renderProducts("all");
    setupEventListeners();
}

function applyTranslations() {
    const t = I18N[currentLang];
    
    // Static text elements
    document.querySelectorAll("[data-i18n]").forEach(el => {
        const key = el.getAttribute("data-i18n");
        if (t[key]) {
            el.textContent = t[key];
        }
    });

    // Placeholders
    document.querySelectorAll("[data-i18n-ph]").forEach(el => {
        const key = el.getAttribute("data-i18n-ph");
        if (t[key]) {
            el.setAttribute("placeholder", t[key]);
        }
    });
}

function formatPrice(uzsAmount) {
    const curr = CURRENCIES[currentCurrency];
    if (currentCurrency === "UZS") {
        return `${uzsAmount.toLocaleString()} ${curr.symbol}`;
    }
    const converted = (uzsAmount / curr.rate).toFixed(curr.decimals);
    if (currentCurrency === "USD") {
        return `${curr.symbol}${converted}`;
    }
    return `${Number(converted).toLocaleString()} ${curr.symbol}`;
}

function renderProducts(filterCategory = "all") {
    const container = document.getElementById("productGrid");
    container.innerHTML = "";

    const filtered = filterCategory === "all" 
        ? PRODUCTS 
        : PRODUCTS.filter(p => p.category === filterCategory);

    filtered.forEach(p => {
        const card = document.createElement("div");
        card.className = "bg-white rounded-2xl overflow-hidden shadow-lg border border-amber-100 hover:shadow-2xl transition duration-300 flex flex-col group";

        const specsHtml = p.specs[currentLang].slice(0, 3).map(s => 
            `<li class="flex items-center text-xs text-stone-600 mb-1">
                <span class="inline-block w-1.5 h-1.5 rounded-full bg-amber-600 mr-2"></span>${s}
            </li>`
        ).join("");

        card.innerHTML = `
            <div class="relative overflow-hidden h-56 bg-stone-100">
                <img src="${p.image}" alt="${p.name[currentLang]}" 
                     class="w-full h-full object-cover group-hover:scale-105 transition duration-500">
                <div class="absolute top-3 left-3 bg-amber-700/90 text-amber-50 text-xs font-semibold px-3 py-1 rounded-full backdrop-blur-sm shadow">
                    ${p.badge[currentLang]}
                </div>
                <div class="absolute bottom-3 right-3 bg-black/60 text-white text-xs px-2.5 py-1 rounded-md backdrop-blur-sm">
                    ${p.artisan[currentLang]}
                </div>
            </div>

            <div class="p-6 flex-1 flex flex-col justify-between">
                <div>
                    <h3 class="text-xl font-bold text-stone-900 group-hover:text-amber-800 transition">
                        ${p.name[currentLang]}
                    </h3>
                    <p class="text-sm text-stone-600 mt-2 line-clamp-2">
                        ${p.desc[currentLang]}
                    </p>
                    <ul class="mt-4 mb-4 pt-3 border-t border-stone-100">
                        ${specsHtml}
                    </ul>
                </div>

                <div>
                    <div class="flex items-baseline justify-between mb-4">
                        <span class="text-xs uppercase tracking-wider text-stone-400 font-medium">Narxi / Price</span>
                        <span class="text-2xl font-extrabold text-amber-900">${formatPrice(p.priceUZS)}</span>
                    </div>

                    <div class="grid grid-cols-2 gap-2">
                        <button onclick="openProductModal('${p.id}')" 
                                class="w-full bg-stone-900 hover:bg-stone-800 text-white py-2.5 rounded-xl text-sm font-semibold transition flex items-center justify-center gap-1 shadow">
                            <svg class="w-4 h-4 text-amber-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/></svg>
                            ${I18N[currentLang].btnDetails}
                        </button>
                        <a href="https://t.me/${TELEGRAM_BOT_USERNAME}?start=${p.id}" target="_blank" 
                           class="w-full bg-sky-600 hover:bg-sky-500 text-white py-2.5 rounded-xl text-sm font-semibold transition flex items-center justify-center gap-1 shadow">
                            <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm4.64 6.8c-.15 1.58-.8 5.42-1.13 7.19-.14.75-.42 1-.68 1.03-.58.05-1.02-.38-1.58-.75-.88-.58-1.38-.94-2.23-1.5-.99-.65-.35-1.01.22-1.59.15-.15 2.71-2.48 2.76-2.69a.2.2 0 00-.05-.18c-.06-.05-.14-.03-.21-.02-.09.02-1.49.95-4.22 2.79-.4.27-.76.41-1.08.4-.36-.01-1.04-.2-1.55-.37-.63-.2-1.12-.31-1.08-.66.02-.18.27-.36.74-.55 2.92-1.27 4.86-2.11 5.83-2.51 2.78-1.16 3.35-1.36 3.73-1.36.08 0 .27.02.39.12.1.08.13.19.14.27-.01.06.01.24 0 .37z"/></svg>
                            Telegram AI
                        </a>
                    </div>
                </div>
            </div>
        `;
        container.appendChild(card);
    });
}

function openProductModal(productId) {
    selectedProduct = PRODUCTS.find(p => p.id === productId);
    if (!selectedProduct) return;

    const t = I18N[currentLang];
    document.getElementById("modalTitle").textContent = selectedProduct.name[currentLang];
    document.getElementById("modalImg").src = selectedProduct.image;
    document.getElementById("modalDesc").textContent = selectedProduct.desc[currentLang];
    document.getElementById("modalPrice").textContent = formatPrice(selectedProduct.priceUZS);
    document.getElementById("modalArtisan").textContent = selectedProduct.artisan[currentLang];

    const specsList = document.getElementById("modalSpecs");
    specsList.innerHTML = selectedProduct.specs[currentLang].map(s => `<li>• ${s}</li>`).join("");

    const botLink = document.getElementById("modalBotLink");
    botLink.href = `https://t.me/${TELEGRAM_BOT_USERNAME}?start=${selectedProduct.id}`;

    // Engraving visibility
    const engravingBox = document.getElementById("engravingContainer");
    if (selectedProduct.category === "knives") {
        engravingBox.classList.remove("hidden");
    } else {
        engravingBox.classList.add("hidden");
    }

    document.getElementById("productModal").classList.remove("hidden");
    document.body.style.overflow = "hidden";
}

function closeProductModal() {
    document.getElementById("productModal").classList.add("hidden");
    document.body.style.overflow = "auto";
}

function setupEventListeners() {
    // Language change
    document.getElementById("langSelect").addEventListener("change", (e) => {
        currentLang = e.target.value;
        localStorage.setItem("vitrina_lang", currentLang);
        applyTranslations();
        renderProducts(document.querySelector(".filter-btn.active")?.dataset.filter || "all");
    });

    // Currency change
    document.getElementById("currencySelect").addEventListener("change", (e) => {
        currentCurrency = e.target.value;
        localStorage.setItem("vitrina_currency", currentCurrency);
        renderProducts(document.querySelector(".filter-btn.active")?.dataset.filter || "all");
        if (selectedProduct) {
            document.getElementById("modalPrice").textContent = formatPrice(selectedProduct.priceUZS);
        }
    });

    // Filter buttons
    document.querySelectorAll(".filter-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            document.querySelectorAll(".filter-btn").forEach(b => {
                b.classList.remove("active", "bg-amber-800", "text-white");
                b.classList.add("bg-white", "text-stone-700");
            });
            btn.classList.add("active", "bg-amber-800", "text-white");
            btn.classList.remove("bg-white", "text-stone-700");
            renderProducts(btn.dataset.filter);
        });
    });

    // Order form submit
    document.getElementById("orderForm").addEventListener("submit", (e) => {
        e.preventDefault();
        const name = document.getElementById("orderName").value;
        const phone = document.getElementById("orderPhone").value;
        const address = document.getElementById("orderAddress").value;
        const engraving = document.getElementById("orderEngraving")?.value || "";

        alert(`✅ ${I18N[currentLang].orderSuccess}\n\n📦 ${selectedProduct.name[currentLang]}\n👤 ${name}\n📞 ${phone}\n📍 ${address}`);
        closeProductModal();
    });
}

document.addEventListener("DOMContentLoaded", initApp);
