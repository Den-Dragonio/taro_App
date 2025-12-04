import kivy
# --- 1. ВИМИКАЄМО ЧЕРВОНІ КРУГИ (ЦЕ МАЄ БУТИ НАЙПЕРШИМ) ---
from kivy.config import Config
Config.set('input', 'mouse', 'mouse,multitouch_on_demand')
# ---------------------------------------------------------

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivy.core.window import Window
from kivy.core.image import Image as CoreImage

import ui_components 
from screens_menu import StartScreen, SelectionScreen
from game_universal import UniversalGameScreen 

kivy.require('2.3.0')

class TaroApp(App):
    def build(self):
        self.title = 'Містичний Таро'
        Window.size = (1000, 600)
        
        # --- 2. ВИПРАВЛЯЄМО БІЛИЙ СПАЛАХ ---
        # Робимо колір "пустоти" темно-коричневим/чорним.
        # Тепер, поки вантажиться картинка, юзер бачить темряву, а не біле світло.
        Window.clearcolor = (0.05, 0.05, 0.05, 1)
        # -----------------------------------

        # ПРЕЛОАДИНГ (Щоб картинки не тупили)
        images_to_load = [
            'images/bg_main.png',
            'images/bg_parchment.png',
            'images/bg_guess.png',
            'images/card_back.png',
            'images/card_family.png',
            'images/card_money.png',
            'images/card_love.png',
            'images/card_luck.png'
        ]
        for img in images_to_load:
            try:
                CoreImage(img) 
            except:
                pass

        Window.bind(on_keyboard=self.on_key)

        # transition=FadeTransition(duration=0.1) - дуже швидкий перехід
        sm = ScreenManager(transition=FadeTransition(duration=0.1))
        
        sm.add_widget(StartScreen(name='start'))
        sm.add_widget(SelectionScreen(name='selection'))
        sm.add_widget(UniversalGameScreen(name='game'))
        
        return sm

    def on_key(self, window, key, *args):
        if key == 27: # ESC
            if self.root.current == 'start':
                return False
            elif self.root.current == 'selection':
                self.root.current = 'start'
                return True
            elif self.root.current == 'game':
                self.root.current = 'selection'
                return True
        return False

if __name__ == '__main__':
    TaroApp().run()