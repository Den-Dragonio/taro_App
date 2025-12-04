from kivy.lang import Builder
from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty
from zodiac_helper import ZodiacManager
from ui_components import HoverButton

# --- ДИЗАЙН ІНТЕРФЕЙСУ ---
Builder.load_string("""
<SetupScreen>:
    FloatLayout:
        canvas.before:
            Color:
                rgb: 0.05, 0.05, 0.1
            Rectangle:
                pos: self.pos
                size: self.size

        # ВЕРХНЯ ПАНЕЛЬ
        BoxLayout:
            size_hint: 1, 0.08
            pos_hint: {'top': 1}
            padding: 15
            canvas.before:
                Color:
                    rgba: 0, 0, 0, 0.3
                Rectangle:
                    pos: self.pos
                    size: self.size
            
            Label:
                text: root.current_date
                font_size: '16sp'
                halign: 'left'
                text_size: self.size
                color: 0.8, 0.8, 1, 1
            
            Label:
                text: root.moon_phase
                font_size: '16sp'
                halign: 'right'
                text_size: self.size
                color: 1, 1, 0.8, 1

        # ЦЕНТРАЛЬНА ЧАСТИНА
        BoxLayout:
            orientation: 'vertical'
            size_hint: 0.6, 0.85
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            spacing: 15

            # 1. КОЛОДА
            Label:
                text: "Оберіть колоду:"
                size_hint_y: None
                height: 30
                color: 0.6, 0.6, 0.8, 1

            BoxLayout:
                size_hint_y: None
                height: 40
                spacing: 10
                ToggleButton:
                    text: "Райдер-Уейт"
                    group: 'deck'
                    state: 'down'
                    allow_no_selection: False
                ToggleButton:
                    text: "Марсельське"
                    group: 'deck'
                    allow_no_selection: False

            # 2. КІЛЬКІСТЬ
            Label:
                text: "Кількість карт:"
                size_hint_y: None
                height: 30
                color: 0.6, 0.6, 0.8, 1

            BoxLayout:
                size_hint_y: None
                height: 40
                spacing: 10
                ToggleButton:
                    text: "1 Карта"
                    group: 'count'
                    state: 'down'
                    allow_no_selection: False
                ToggleButton:
                    text: "3 Карти"
                    group: 'count'
                    allow_no_selection: False

            # 3. ДАТА НАРОДЖЕННЯ
            Label:
                text: "Введіть дату народження:"
                size_hint_y: None
                height: 30
                color: 0.6, 0.6, 0.8, 1

            BoxLayout:
                size_hint_y: None
                height: 40
                spacing: 10
                
                TextInput:
                    id: input_day
                    hint_text: "ДД"
                    multiline: False
                    input_filter: 'int'
                    write_tab: False
                
                TextInput:
                    id: input_month
                    hint_text: "ММ"
                    multiline: False
                    input_filter: 'int'
                    write_tab: False

                TextInput:
                    id: input_year
                    hint_text: "РРРР"
                    multiline: False
                    input_filter: 'int'
                    write_tab: False

                Button:
                    text: "ОК"
                    size_hint_x: 0.4
                    background_color: 0.3, 0.6, 0.3, 1
                    on_release: root.calculate_profile()

            # 4. РЕЗУЛЬТАТ РОЗРАХУНКУ
            Label:
                text: root.profile_result
                size_hint_y: 0.3
                halign: 'center'
                valign: 'middle'
                text_size: self.size
                color: 1, 0.8, 0.4, 1

            # 5. КНОПКА ДАЛІ
            HoverButton:
                text: "ПЕРЕЙТИ ДО ВОРОЖІННЯ"
                size_hint_y: None
                height: 60
                on_release: root.go_to_game()
""")

# --- ЛОГІКА ЕКРАНУ ---
class SetupScreen(Screen):
    current_date = StringProperty("")
    moon_phase = StringProperty("")
    profile_result = StringProperty("Введіть дату для розрахунку...")
    
    # Сюди ми запишемо, яку гру вибрав користувач (сім'я, гроші...)
    target_game_screen = StringProperty("")

    def on_enter(self):
        # При вході на екран оновлюємо дату
        d, m = ZodiacManager.get_current_date_info()
        self.current_date = f"Сьогодні: {d}"
        self.moon_phase = m

    def calculate_profile(self):
        # Зчитуємо поля вводу
        d_text = self.ids.input_day.text
        m_text = self.ids.input_month.text
        y_text = self.ids.input_year.text

        if d_text and m_text and y_text:
            try:
                day = int(d_text)
                month = int(m_text)
                year = int(y_text)
                
                sign, element = ZodiacManager.get_zodiac_sign(day, month)
                chinese = ZodiacManager.get_chinese_zodiac(year)
                
                self.profile_result = (
                    f"Знак: {sign} ({element})\n"
                    f"Рік: {chinese}\n"
                    f"Астральний фон сприятливий."
                )
            except ValueError:
                self.profile_result = "Некоректна дата!"
        else:
            self.profile_result = "Заповніть всі поля!"

    def go_to_game(self):
        # Якщо ми знаємо, куди йти - йдемо
        if self.target_game_screen:
            self.manager.current = self.target_game_screen
        else:
            self.profile_result = "Помилка вибору гри!"