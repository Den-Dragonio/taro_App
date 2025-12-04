from kivy.lang import Builder
from kivy.uix.screenmanager import Screen

KV = """
<FamilyScreen>:
    FloatLayout:
        canvas.before:
            Color:
                rgb: 0.2, 0.1, 0.05 # Коричневий фон для сім'ї
            Rectangle:
                pos: self.pos
                size: self.size
        
        Label:
            text: "Ворожіння на СІМ'Ю"
            font_size: '40sp'
            pos_hint: {'center_x': 0.5, 'center_y': 0.8}

        Button:
            text: "Назад"
            size_hint: 0.1, 0.05
            pos_hint: {'x': 0.02, 'top': 0.98}
            on_release: root.manager.current = 'selection'
"""
Builder.load_string(KV)

class FamilyScreen(Screen):
    pass