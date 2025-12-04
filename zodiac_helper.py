from datetime import datetime, date

class ZodiacManager:
    @staticmethod
    def normalize_year(y):
        if y < 100:
            current_year_short = datetime.now().year % 100
            if y > current_year_short + 10: return 1900 + y
            else: return 2000 + y
        return y

    @staticmethod
    def validate_date(d, m, y):
        y = ZodiacManager.normalize_year(y)
        if not (1900 <= y <= 2100): return False, "Рік некоректний", y
        if not (1 <= m <= 12): return False, "Місяць 1-12", y
        try:
            date(y, m, d)
        except ValueError: return False, "День не існує", y
        return True, "", y

    @staticmethod
    def get_zodiac_sign(day, month):
        checks = [(20,1,"Козеріг","earth"), (19,2,"Водолій","air"), (20,3,"Риби","water"),
                  (20,4,"Овен","fire"), (21,5,"Телець","earth"), (21,6,"Близнюки","air"),
                  (22,7,"Рак","water"), (23,8,"Лев","fire"), (23,9,"Діва","earth"),
                  (23,10,"Терези","air"), (22,11,"Скорпіон","water"), (21,12,"Стрілець","fire"),
                  (31,12,"Козеріг","earth")]
        for d, m, sign, element in checks:
            if (month == m and day <= d) or (month == m - 1 and day > d):
                return sign, element
        return "Козеріг", "earth"

    @staticmethod
    def get_element_name_ua(elem_code):
        names = {"fire": "Вогонь", "water": "Вода", "air": "Повітря", "earth": "Земля"}
        return names.get(elem_code, "Невідомо")

    @staticmethod
    def get_chinese_zodiac(year):
        animals = ['Мавпа', 'Півень', 'Собака', 'Свиня', 'Щур', 'Бик', 
                   'Тигр', 'Кролик', 'Дракон', 'Змія', 'Кінь', 'Коза']
        return animals[year % 12]

    @staticmethod
    def get_numerology_card(d, m, y):
        total = sum(int(digit) for digit in str(d) + str(m) + str(y))
        while total > 22:
            total -= 22
        cards = {
            1: "I. Маг", 2: "II. Жриця", 3: "III. Імператриця", 4: "IV. Імператор",
            5: "V. Ієрофант", 6: "VI. Закохані", 7: "VII. Колісниця", 8: "VIII. Сила",
            9: "IX. Відлюдник", 10: "X. Колесо Фортуни", 11: "XI. Справедливість",
            12: "XII. Повішений", 13: "XIII. Смерть", 14: "XIV. Помірність",
            15: "XV. Диявол", 16: "XVI. Вежа", 17: "XVII. Зірка", 18: "XVIII. Місяць",
            19: "XIX. Сонце", 20: "XX. Суд", 21: "XXI. Світ", 22: "0. Дурень", 0: "0. Дурень"
        }
        return cards.get(total, "Невідомо")

    @staticmethod
    def get_planetary_status():
        day = datetime.now().day
        if day % 3 == 0: return "Венера у Терезах"
        elif day % 3 == 1: return "Марс в Овні"
        else: return "Меркурій директний"

    # --- ФУНКЦІЯ ДЛЯ ГОЛОВНОГО МЕНЮ (ПОВЕРТАЄ ПОРАДУ І КОЛІР) ---
    @staticmethod
    def get_moon_advice():
        now = datetime.now()
        diff = date.today() - date(2000, 1, 6)
        day_moon = diff.days % 29.53
        
        # Повертає: (Назва, Порада, Колір RGB)
        if day_moon < 1.8: 
            return "Новий Місяць", "Час планувати, але не діяти.\nЕнергія на нулі.", (0.7, 0.7, 1, 1)
        elif day_moon < 14:
            return "Зростаючий Місяць", "Енергія прибуває.\nІдеально для нових починань\nта ворожінь на майбутнє.", (0.6, 1, 0.6, 1)
        elif day_moon < 16:
            return "Повний Місяць", "Пік магічної сили.\nКарти скажуть чисту правду.\nОбережно з емоціями.", (1, 0.9, 0.5, 1)
        else:
            return "Спадаючий Місяць", "Час позбуватися зайвого.\nДобре гадати на завершення справ.", (1, 0.7, 0.7, 1)

    # --- ФУНКЦІЯ ДЛЯ ГРИ (ПОВЕРТАЄ НОМЕР ДНЯ ДЛЯ РОЗРАХУНКІВ) ---
    @staticmethod
    def get_moon_info():
        now = datetime.now()
        diff = date.today() - date(2000, 1, 6)
        lunar_age_days = diff.days % 29.53
        lunar_day = int(lunar_age_days) + 1
        
        if lunar_age_days < 1.8: phase = "Новий Місяць"
        elif lunar_age_days < 7.4: phase = "Зростаючий"
        elif lunar_age_days < 11.1: phase = "1-ша чверть"
        elif lunar_age_days < 14.8: phase = "Зростаючий"
        elif lunar_age_days < 18.5: phase = "Повний Місяць"
        elif lunar_age_days < 22.2: phase = "Спадаючий"
        elif lunar_age_days < 25.9: phase = "Остання чверть"
        else: phase = "Спадаючий"
        
        return phase, lunar_day

    @staticmethod
    def get_current_date_info():
        now = datetime.now()
        date_str = now.strftime("%d.%m.%Y")
        phase, _, _ = ZodiacManager.get_moon_advice()
        return date_str, phase
    
    @staticmethod
    def get_animal_affinity(year):
        """Повертає масть, яка підходить цьому року"""
        # Цикл китайського календаря:
        # 0-Мавпа, 1-Півень, 2-Собака, 3-Свиня, 4-Щур, 5-Бик, 
        # 6-Тигр, 7-Кролик, 8-Дракон, 9-Змія, 10-Кінь, 11-Коза
        
        rem = year % 12
        
        # 1. ГРУПА РАЗУМУ (Мечі) - Щур(4), Дракон(8), Мавпа(0)
        if rem in [4, 8, 0]: 
            return "swords", "Інтелект (Мечі)"
            
        # 2. ГРУПА ДІЇ (Жезли) - Тигр(6), Кінь(10), Собака(2)
        elif rem in [6, 10, 2]: 
            return "wands", "Енергія (Жезли)"
            
        # 3. ГРУПА ПОЧУТТІВ (Кубки) - Кролик(7), Коза(11), Свиня(3)
        elif rem in [7, 11, 3]: 
            return "cups", "Емоції (Кубки)"
            
        # 4. ГРУПА МАТЕРІЇ (Пентаклі) - Бик(5), Змія(9), Півень(1)
        else: 
            return "pents", "Практичність (Пентаклі)"