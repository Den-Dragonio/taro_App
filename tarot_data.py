# База даних карт з точними назвами файлів

TAROT_DECK = {}

# --- ОНОВЛЕНА ФУНКЦІЯ: ДОДАНО KEYWORDS ---
def add_card(id_name, file_name, card_name, keywords, descriptions, element="spirit", ctype="minor"):
    TAROT_DECK[id_name] = {
        "name": card_name,
        "image": f"images/tarot/{file_name}",
        "keywords": keywords, # НОВЕ ПОЛЕ: Короткі значення
        "desc": descriptions,
        "element": element, 
        "type": ctype       
    }

# ================= СТАРШІ АРКАНИ =================
# (id, filename, name, KEYWORDS)
majors = [
    ("major_00", "RWS_Tarot_00_Fool.jpg", "0. Дурень", "Початок, потенціал, невинність, свобода, ризик"),
    ("major_01", "RWS_Tarot_01_Magician.jpg", "I. Маг", "Воля, майстерність, ресурси, маніпуляція"),
    ("major_02", "RWS_Tarot_02_High_Priestess.jpg", "II. Верховна Жриця", "Інтуїція, таємниця, підсвідомість, мудрість"),
    ("major_03", "RWS_Tarot_03_Empress.jpg", "III. Імператриця", "Родючість, краса, природа, достаток"),
    ("major_04", "RWS_Tarot_04_Emperor.jpg", "IV. Імператор", "Влада, структура, авторитет, захист"),
    ("major_05", "RWS_Tarot_05_Hierophant.jpg", "V. Ієрофант", "Традиції, духовність, навчання, віра"),
    ("major_06", "RWS_Tarot_06_Lovers.jpg", "VI. Закохані", "Вибір, кохання, гармонія, союз"),
    ("major_07", "RWS_Tarot_07_Chariot.jpg", "VII. Колісниця", "Перемога, контроль, рух вперед, амбіції"),
    ("major_08", "RWS_Tarot_08_Strength.jpg", "VIII. Сила", "Сміливість, терпіння, внутрішня сила, м'який контроль"),
    ("major_09", "RWS_Tarot_09_Hermit.jpg", "IX. Відлюдник", "Пошук істини, самотність, мудрість, самоаналіз"),
    ("major_10", "RWS_Tarot_10_Wheel_of_Fortune.jpg", "X. Колесо Фортуни", "Доля, зміни, цикл, удача"),
    ("major_11", "RWS_Tarot_11_Justice.jpg", "XI. Справедливість", "Правда, закон, карма, баланс"),
    ("major_12", "RWS_Tarot_12_Hanged_Man.jpg", "XII. Повішений", "Жертва, новий погляд, пауза, очікування"),
    ("major_13", "RWS_Tarot_13_Death.jpg", "XIII. Смерть", "Кінець, трансформація, перехід, відпускання"),
    ("major_14", "RWS_Tarot_14_Temperance.jpg", "XIV. Помірність", "Баланс, зцілення, терпіння, алхімія"),
    ("major_15", "RWS_Tarot_15_Devil.jpg", "XV. Диявол", "Залежність, матеріалізм, спокуса, тінь"),
    ("major_16", "RWS_Tarot_16_Tower.jpg", "XVI. Вежа", "Руйнування, катастрофа, раптове прозріння"),
    ("major_17", "RWS_Tarot_17_Star.jpg", "XVII. Зірка", "Надія, натхнення, духовність, зцілення"),
    ("major_18", "RWS_Tarot_18_Moon.jpg", "XVIII. Місяць", "Ілюзії, страхи, сни, інтуїція"),
    ("major_19", "RWS_Tarot_19_Sun.jpg", "XIX. Сонце", "Радість, успіх, вітальність, ясність"),
    ("major_20", "RWS_Tarot_20_Judgement.jpg", "XX. Суд", "Відродження, поклик, прощення, підсумок"),
    ("major_21", "RWS_Tarot_21_World.jpg", "XXI. Світ", "Завершення, цілісність, подорож, досягнення"),
]

for mid, fname, uname, kwords in majors:
    add_card(mid, fname, uname, kwords, [
        "Ця карта символізує важливий життєвий урок.",
        "Енергія цього Аркана вплине на ваше найближче майбутнє.",
        "Доля втручається у ваші плани."
    ], element="spirit", ctype="major")

# ================= МОЛОДШІ АРКАНИ =================
suits_map = {
    "Cups":   {"ua": "Кубків",    "elem": "water", "kw": "Емоції, любов, інтуїція"},
    "Pents":  {"ua": "Пентаклів", "elem": "earth", "kw": "Гроші, робота, майно"},
    "Swords": {"ua": "Мечів",     "elem": "air",   "kw": "Розум, конфлікти, рішення"},
    "Wands":  {"ua": "Жезлів",    "elem": "fire",  "kw": "Дія, пристрасть, енергія"}
}

ranks = ["Туз", "Двійка", "Трійка", "Четвірка", "П'ятірка", "Шістка", "Сімка", "Вісімка", "Дев'ятка", "Десятка", "Паж", "Лицар", "Королева", "Король"]

for eng_suit, data in suits_map.items():
    for i in range(1, 15):
        num_str = str(i).zfill(2) 
        filename = f"{eng_suit}{num_str}.jpg"
        card_id = f"{eng_suit.lower()}_{num_str}"
        card_name = f"{ranks[i-1]} {data['ua']}"
        
        # Генеруємо прості ключові слова для молодших
        card_keywords = f"{data['kw']}, {ranks[i-1].lower()}"
        
        add_card(card_id, filename, card_name, card_keywords, [
            f"Карта {card_name} вказує на події у сфері {data['ua']}.",
            "Ситуація вимагає уваги до деталей цієї масті.",
            "Знак, на який варто звернути увагу."
        ], element=data['elem'], ctype="minor")

# Приклад унікальних описів (якщо треба)
if "major_00" in TAROT_DECK:
    TAROT_DECK["major_00"]["desc"] = ["Новий початок.", "Стрибок у невідоме."]