from kivy.lang import Builder
from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty, ListProperty
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from zodiac_helper import ZodiacManager 
from tarot_data import TAROT_DECK 
from ui_components import FlippableCard 
import random
import os

Builder.load_string("""
<SpinnerOption>:
    background_normal: ''
    background_color: 0.3, 0.25, 0.2, 1
    color: 1, 0.9, 0.8, 1
    height: 30

<UniversalGameScreen>:
    FloatLayout:
        Image:
            source: root.bg_source 
            allow_stretch: True
            keep_ratio: False
            color: (1, 1, 1, 1) if 'parchment' in root.bg_source else (0.5, 0.5, 0.5, 1)

        # ЦЕНТРАЛЬНА ЗОНА
        BoxLayout:
            orientation: 'vertical'
            size_hint: 0.65, 0.9
            pos_hint: {'center_x': 0.65, 'center_y': 0.5} 
            spacing: 10

            BoxLayout:
                id: cards_area
                orientation: 'horizontal'
                size_hint: 1, 0.60
                spacing: 20
                padding: [0, 10, 0, 0]
                pos_hint: {'center_x': 0.5}

            # ТЕКСТ ПРОРОЦТВА
            ScrollView:
                size_hint: 1, 0.40
                bar_width: 10
                canvas.before:
                    Color:
                        rgba: 0, 0, 0, 0.7 
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [10]
                
                Label:
                    text: root.prediction_text
                    size_hint_y: None
                    height: self.texture_size[1]
                    text_size: self.width - 20, None
                    halign: 'center'
                    valign: 'top'
                    font_size: '16sp'
                    color: 1, 0.95, 0.8, 1 
                    markup: True
                    padding: [10, 15]

        # ПАНЕЛЬ НАЛАШТУВАНЬ (Зліва)
        BoxLayout:
            orientation: 'vertical'
            size_hint: None, None
            width: 340
            height: 550
            pos_hint: {'x': 0.02, 'top': 0.98}
            spacing: 10
            canvas.before:
                Color:
                    rgba: 0.2, 0.15, 0.1, 0.95
                RoundedRectangle:
                    size: self.size
                    pos: self.pos
                    radius: [15]
                Color:
                    rgba: 0.6, 0.5, 0.3, 1
                Line:
                    rounded_rectangle: (self.x, self.y, self.width, self.height, 15)
                    width: 1.2
            padding: 20

            Label:
                text: root.game_category
                font_size: '22sp'
                bold: True
                color: 1, 0.8, 0.4, 1
                size_hint_y: None
                height: 40

            # ... (Елементи інтерфейсу ті самі: Deck, Count, Date Inputs) ...
            Label:
                text: "Колода:"
                size_hint_y: None
                height: 20
                color: 0.9, 0.8, 0.7, 1
            Spinner:
                id: deck_spinner
                text: 'Райдер-Уейт'
                values: ('Райдер-Уейт', 'Марсельське', 'Таро Тота')
                size_hint_y: None
                height: 40
                background_normal: ''
                background_color: 0.4, 0.3, 0.2, 1
            Label:
                text: "Кількість карт:"
                size_hint_y: None
                height: 20
                color: 0.9, 0.8, 0.7, 1
            Spinner:
                id: count_spinner
                text: '1 Карта'
                values: ('1 Карта', '2 Карти', '3 Карти', '4 Карти', '5 Карт')
                size_hint_y: None
                height: 40
                background_normal: ''
                background_color: 0.4, 0.3, 0.2, 1
            Label:
                text: "Дата народження:"
                size_hint_y: None
                height: 20
                color: 0.9, 0.8, 0.7, 1
            BoxLayout:
                size_hint_y: None
                height: 40
                spacing: 5
                TextInput:
                    id: in_day
                    hint_text: "ДД"
                    multiline: False
                    write_tab: False
                    input_filter: 'int'
                    background_color: 0.9, 0.85, 0.8, 1
                    foreground_color: 0.2, 0.1, 0, 1
                    padding_y: [10, 0]
                    halign: 'center'
                    on_text_validate: in_month.focus = True
                TextInput:
                    id: in_month
                    hint_text: "ММ"
                    multiline: False
                    write_tab: False
                    input_filter: 'int'
                    background_color: 0.9, 0.85, 0.8, 1
                    foreground_color: 0.2, 0.1, 0, 1
                    padding_y: [10, 0]
                    halign: 'center'
                    on_text_validate: in_year.focus = True
                TextInput:
                    id: in_year
                    hint_text: "РРРР"
                    multiline: False
                    write_tab: False
                    input_filter: 'int'
                    background_color: 0.9, 0.85, 0.8, 1
                    foreground_color: 0.2, 0.1, 0, 1
                    padding_y: [10, 0]
                    halign: 'center'
                    on_text_validate: root.start_reading()

            Label:
                text: root.astro_info
                size_hint_y: None
                height: 120
                text_size: self.size
                halign: 'center'
                valign: 'middle'
                color: 0.5, 1, 0.5, 1
                font_size: '13sp'
                line_height: 1.1
                markup: True

            Widget:
                size_hint_y: 1 
            Button:
                text: "ВОРОЖИТИ"
                size_hint_y: None
                height: 50
                background_normal: ''
                background_color: 0.3, 0.5, 0.3, 1
                font_size: '16sp'
                bold: True
                on_release: root.start_reading()
            Button:
                text: "МЕНЮ"
                size_hint_y: None
                height: 40
                background_normal: ''
                background_color: 0.5, 0.2, 0.2, 1
                on_release: root.manager.current = 'selection'
""")

class UniversalGameScreen(Screen):
    game_category = StringProperty("")
    astro_info = StringProperty("") 
    bg_source = StringProperty('')
    prediction_text = StringProperty("")
    
    revealed_cards = ListProperty([]) 
    total_cards_to_draw = 0
    user_element_code = ""

    def on_enter(self):
        self.ids.cards_area.clear_widgets()
        self.astro_info = "Введіть дату народження..."
        self.prediction_text = ""
        self.revealed_cards = []
        
        # Фон
        cat = self.game_category.upper()
        new_bg = 'images/bg_parchment.png'
        if not os.path.exists(new_bg): new_bg = 'images/bg_main.png'

        if "ЛЮБОВ" in cat and os.path.exists('images/bg_love.png'): new_bg = 'images/bg_love.png'
        elif "ФІНАНСИ" in cat and os.path.exists('images/bg_money.png'): new_bg = 'images/bg_money.png'
        elif "УСПІХ" in cat and os.path.exists('images/bg_success.png'): new_bg = 'images/bg_success.png'
        elif "СІМ" in cat and os.path.exists('images/bg_family.png'): new_bg = 'images/bg_family.png'
        
        self.bg_source = new_bg

    def start_reading(self):
        d_txt = self.ids.in_day.text
        m_txt = self.ids.in_month.text
        y_txt = self.ids.in_year.text

        if not d_txt or not m_txt or not y_txt:
            self.astro_info = "Введіть дату повністю!"
            return

        try:
            day = int(d_txt)
            month = int(m_txt)
            year = int(y_txt)
            
            is_valid, msg, real_year = ZodiacManager.validate_date(day, month, year)
            if not is_valid:
                self.astro_info = f"[color=ff5555]{msg}[/color]"
                return
            
            # --- ДАНІ КОРИСТУВАЧА ---
            sign, element_code = ZodiacManager.get_zodiac_sign(day, month)
            self.user_element_code = element_code 
            
            element_name = ZodiacManager.get_element_name_ua(element_code)
            chinese = ZodiacManager.get_chinese_zodiac(real_year)
            num_card = ZodiacManager.get_numerology_card(day, month, real_year)
            planets = ZodiacManager.get_planetary_status()
            
            self.astro_info = (
                f"[b]Знак:[/b] {sign} ({element_name})\n"
                f"[b]Рік:[/b] {chinese}\n"
                f"[b]Аркан Долі:[/b] {num_card}\n"
                f"[b]Планети:[/b] {planets}\n"
                f"[i]Фон сприятливий[/i]"
            )
            
            self.prediction_text = "Відкрийте карти..."
            self.revealed_cards = [] 
            self.total_cards_to_draw = int(self.ids.count_spinner.text.split()[0])
            self.spawn_cards(self.total_cards_to_draw)
            
        except ValueError:
            self.astro_info = "Перевірте цифри!"

    def spawn_cards(self, count):
        area = self.ids.cards_area
        area.clear_widgets()
        
        all_ids = list(TAROT_DECK.keys())
        chosen_ids = random.sample(all_ids, k=min(count, len(all_ids)))
        
        for card_id in chosen_ids:
            card = FlippableCard()
            data = TAROT_DECK.get(card_id)
            if data:
                card.real_image = data['image']
                card.card_name = data['name']
                card.card_desc = random.choice(data['desc'])
                card.card_id_code = card_id
                
                # Формуємо текст з Арканом та Стихією
                card_type = "СА" if data.get('type') == 'major' else "МА"
                elem_ua = ZodiacManager.get_element_name_ua(data.get('element', 'spirit'))
                if data.get('element') == 'spirit': elem_ua = "Ефір (Дух)"
                
                kw = data.get('keywords', '...')
                
                # Додаємо інформацію про Аркан
                card.full_info_text = (
                    f"[b]{data['name']}[/b]\n"
                    f"[size=14]Тип: {card_type} | Стихія: {elem_ua}[/size]\n"
                    f"[i]{kw}[/i]\n\n"
                    f"{random.choice(data['desc'])}"
                )
                
                card.callback_function = self.on_card_revealed
            area.add_widget(card)

    def on_card_revealed(self, card_object):
        self.revealed_cards.append(card_object)
        
        # Виводимо опис відкритих
        new_text = ""
        for i, c in enumerate(self.revealed_cards):
            if hasattr(c, 'full_info_text'):
                new_text += f"{c.full_info_text}\n\n"
            else:
                new_text += f"[b]{c.card_name}[/b]\n{c.card_desc}\n\n"
        
        # ЗАГАЛЬНИЙ АНАЛІЗ
        if len(self.revealed_cards) == self.total_cards_to_draw:
            synthesis = self.analyze_spread_by_sphere(self.revealed_cards)
            new_text += f"\n[b][color=ffff00]--- РЕЗУЛЬТАТ РОЗКЛАДУ ---[/color][/b]\n{synthesis}"
            
        self.prediction_text = new_text

    # --- ГОЛОВНА ЛОГІКА ПО СФЕРАХ ---
    def analyze_spread_by_sphere(self, cards):
        score = 0
        details = []
        
        # 1. Загальні множники (Місяць)
        _, lunar_day = ZodiacManager.get_moon_info()
        if lunar_day in [5, 8, 13]: score += 10; details.append("• День сприяє правді.")
        elif lunar_day == 29: score -= 30; details.append("• [color=ff5555]Важкий місячний день![/color]")
        elif lunar_day == 25: score += 15; details.append("• Інтуїція загострена.")

        # Аналіз мастей
        counts = {'cups': 0, 'wands': 0, 'swords': 0, 'pents': 0, 'major': 0}
        for c in cards:
            data = TAROT_DECK.get(c.card_id_code, {})
            ctype = data.get('type', 'minor')
            celem = data.get('element', 'spirit')
            
            if ctype == 'major': counts['major'] += 1
            elif celem == 'water': counts['cups'] += 1
            elif celem == 'fire': counts['wands'] += 1
            elif celem == 'air': counts['swords'] += 1
            elif celem == 'earth': counts['pents'] += 1

        # 2. ФОРМУЛИ ДЛЯ РІЗНИХ СФЕР
        sphere = self.game_category.upper()
        
        # === СІМ'Я ===
        if "СІМ" in sphere:
            # Бонус: Вода (Кубки) + Земля (Пентаклі)
            score += (counts['cups'] * 20)
            score += (counts['pents'] * 15)
            # Штраф: Повітря (Мечі) - конфлікти
            score -= (counts['swords'] * 15)
            # Жезли - нейтрально/активно
            score += (counts['wands'] * 5)
            
            if counts['cups'] >= 2: details.append("• Карти вказують на гармонію та любов у домі.")
            if counts['swords'] >= 1: details.append("• Є ризик непорозумінь або холодних слів.")
            if counts['pents'] >= 2: details.append("• Фундамент родини міцний і стабільний.")

        # === ФІНАНСИ ===
        elif "ФІНАНСИ" in sphere:
            # Бонус: Земля (Гроші) + Вогонь (Дія)
            score += (counts['pents'] * 25)
            score += (counts['wands'] * 15)
            # Повітря - планування (добре, але мало)
            score += (counts['swords'] * 5)
            # Штраф: Вода (Мрії замість діла)
            score -= (counts['cups'] * 10)

            if counts['pents'] >= 1: details.append("• Відмінний знак для прибутку та майна.")
            if counts['cups'] >= 2: details.append("• [color=ff9999]Забагато емоцій, замало розрахунку.[/color]")
            if counts['wands'] >= 2: details.append("• Час діяти! Бізнес вимагає енергії.")

        # === ЛЮБОВ ===
        elif "ЛЮБОВ" in sphere:
            # Бонус: Вода (Почуття) + Вогонь (Пристрасть)
            score += (counts['cups'] * 25)
            score += (counts['wands'] * 15)
            # Земля - стабільність
            score += (counts['pents'] * 5)
            # Штраф: Повітря (Холод/Розум)
            score -= (counts['swords'] * 20)

            if counts['cups'] >= 1: details.append("• Ваші серця б'ються в унісон.")
            if counts['swords'] >= 1: details.append("• [color=ff9999]Розум заважає почуттям. Можлива сварка.[/color]")
            if counts['wands'] >= 1: details.append("• У стосунках є іскра пристрасті.")

        # === УСПІХ / КАР'ЄРА ===
        elif "УСПІХ" in sphere:
            # Бонус: Старші Аркани + Вогонь
            score += (counts['major'] * 30) # Доля
            score += (counts['wands'] * 20) # Дія
            score += (counts['swords'] * 15) # Інтелект
            score += (counts['pents'] * 10) # Результат
            # Вода тут заважає (сумніви)
            score -= (counts['cups'] * 5)

            if counts['major'] >= 1: details.append("• Сама Доля веде вас до цієї мети.")
            if counts['wands'] >= 2: details.append("• Ваш ентузіазм проб'є будь-які стіни.")
            if counts['cups'] >= 2: details.append("• Відкиньте сумніви, вони гальмують успіх.")

        # 3. ВЕРДИКТ
        if score < 0:
            verdict = "СИТУАЦІЯ СКЛАДНА. Потрібна обережність."
            color = "ff5555"
        elif score < 30:
            verdict = "НЕЙТРАЛЬНИЙ ПРОГНОЗ. Все залежить від вас."
            color = "ffffaa"
        elif score < 70:
            verdict = "ПОЗИТИВНІ ТЕНДЕНЦІЇ. Успіх ймовірний."
            color = "aaffaa"
        else:
            verdict = "ТРІУМФ! Карти обіцяють чудовий результат."
            color = "55ff55"

        return f"[b][color={color}]{verdict}[/color][/b]\n" + "\n".join(details)