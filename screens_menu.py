from kivy.lang import Builder
from kivy.uix.screenmanager import Screen
from ui_components import CategoryCard, HoverButton, MoonWidget
from zodiac_helper import ZodiacManager

Builder.load_string("""
<StartScreen>:
    FloatLayout:
        Image:
            source: 'images/bg_main.png'
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            allow_stretch: True
            keep_ratio: False

        MoonWidget:
            id: moon_widget
            pos_hint: {'x': 0.02, 'top': 0.98}

        HoverButton:
            text: "ПОЧАТИ СЕАНС"
            font_size: '18sp'
            bold: True
            size_hint: 0.13, 0.05
            pos_hint: {'center_x': 0.51, 'center_y': 0.28}
            on_release: root.manager.current = 'selection'

        Label:
            text: "ver 0.9"
            font_size: '12sp'
            color: 1, 1, 1, 0.4
            pos_hint: {'center_x': 0.5, 'y': 0.02}
            size_hint_y: 0.05

<SelectionScreen>:
    FloatLayout:
        BoxLayout:
            orientation: 'horizontal'
            spacing: 2
            padding: 0
            size_hint: 1, 1
            
            CategoryCard:
                image_source: 'images/card_family.png'
                title_text: "СІМ'Я"
                desc_text: 'Рідні та близькі'
                on_release: 
                    root.manager.get_screen('game').game_category = "СІМ'Я"
                    root.manager.current = 'game'

            CategoryCard:
                image_source: 'images/card_money.png'
                title_text: 'ФІНАНСИ'
                desc_text: 'Гроші та кар\\'єра'
                on_release: 
                    root.manager.get_screen('game').game_category = "ФІНАНСИ"
                    root.manager.current = 'game'

            CategoryCard:
                image_source: 'images/card_love.png'
                title_text: 'ЛЮБОВ'
                desc_text: 'Почуття'
                on_release: 
                    root.manager.get_screen('game').game_category = "ЛЮБОВ"
                    root.manager.current = 'game'

            CategoryCard:
                image_source: 'images/card_luck.png'
                title_text: 'УСПІХ'
                desc_text: 'Вдача та доля'
                on_release: 
                    root.manager.get_screen('game').game_category = "УСПІХ"
                    root.manager.current = 'game'
""")

class StartScreen(Screen):
    def on_enter(self):
        phase_name, advice_text, color_rgb = ZodiacManager.get_moon_advice()
        date_str, _ = ZodiacManager.get_current_date_info()
        
        self.ids.moon_widget.phase_name = phase_name
        self.ids.moon_widget.advice_text = f"{phase_name}\n{advice_text}"
        self.ids.moon_widget.advice_color = color_rgb
        # Встановлюємо дату
        self.ids.moon_widget.date_text = date_str

class SelectionScreen(Screen):
    pass