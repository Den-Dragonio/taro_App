from kivy.lang import Builder
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.stencilview import StencilView
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.properties import StringProperty, BooleanProperty, ListProperty, NumericProperty, ObjectProperty
from kivy.animation import Animation
from kivy.uix.image import Image 

# --- КЛАСИ ---
class CardButton(ButtonBehavior, Image):
    pass

class HoverButton(Button):
    default_color = ListProperty([0.1, 0.3, 0.8, 0.4]) 
    hover_color = ListProperty([0.3, 0.6, 1, 0.9])
    current_color = ListProperty([0.1, 0.3, 0.8, 0.4])

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ''
        self.background_color = [0,0,0,0] 
        Window.bind(mouse_pos=self.on_mouse_pos)

    def on_mouse_pos(self, window, pos):
        if not self.get_root_window(): return
        Animation.cancel_all(self, 'current_color')
        if self.collide_point(*pos):
            Animation(current_color=self.hover_color, duration=0.2).start(self)
        else:
            Animation(current_color=self.default_color, duration=0.3).start(self)

class CategoryCard(ButtonBehavior, StencilView):
    image_source = StringProperty('')
    title_text = StringProperty('')
    desc_text = StringProperty('')
    is_hovered = BooleanProperty(False)
    zoom_scale = NumericProperty(1.1) 

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Window.bind(mouse_pos=self.on_mouse_pos)

    def on_mouse_pos(self, window, pos):
        if not self.get_root_window(): return
        if self.collide_point(*pos):
            if not self.is_hovered:
                self.is_hovered = True
                self.animate_hover(True)
        else:
            if self.is_hovered:
                self.is_hovered = False
                self.animate_hover(False)

    def animate_hover(self, hovering):
        lbl = self.ids.desc_label
        Animation.cancel_all(self, 'zoom_scale')
        Animation.cancel_all(lbl, 'opacity')
        
        if hovering:
            Animation(zoom_scale=1.0, duration=0.4, t='out_quad').start(self)
            Animation(opacity=1, duration=0.3).start(lbl)
        else:
            Animation(zoom_scale=1.1, duration=0.4, t='out_quad').start(self)
            Animation(opacity=0, duration=0.2).start(lbl)

class FlippableCard(BoxLayout):
    real_image = StringProperty('')
    card_name = StringProperty('')
    card_desc = StringProperty('')
    
    # ID карти для аналізу (напр. 'cups_02')
    card_id_code = StringProperty('') 
    
    is_flipped = BooleanProperty(False)
    callback_function = ObjectProperty(None)

    def flip(self):
        if self.is_flipped: return
        self.is_flipped = True
        img = self.ids.card_image
        anim = Animation(size_hint_x=0, duration=0.2)
        anim.bind(on_complete=self._flip_step2)
        anim.start(img)

    def _flip_step2(self, anim, widget):
        widget.source = self.real_image
        anim_back = Animation(size_hint_x=1, duration=0.2)
        anim_back.start(widget)
        Animation(opacity=1, duration=0.5).start(self.ids.card_label)
        
        # --- ТУТ БУЛА ПОМИЛКА ---
        if self.callback_function:
            # Ми передаємо SELF (весь об'єкт картки), а не окремі тексти
            self.callback_function(self) 

class MoonWidget(ButtonBehavior, BoxLayout):
    advice_text = StringProperty("")
    date_text = StringProperty("")
    advice_color = ListProperty([1, 1, 1, 1])
    is_hovered = BooleanProperty(False)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Window.bind(mouse_pos=self.on_mouse_pos)

    def on_mouse_pos(self, window, pos):
        if not self.get_root_window(): return
        if self.ids.moon_icon.collide_point(*pos):
            if not self.is_hovered:
                self.is_hovered = True
                Animation(opacity=1, duration=0.3).start(self.ids.tooltip)
        else:
            if self.is_hovered:
                self.is_hovered = False
                Animation(opacity=0, duration=0.2).start(self.ids.tooltip)

# --- ДИЗАЙН ---
Builder.load_string("""
<HoverButton>:
    canvas.before:
        Color:
            rgba: self.current_color
        RoundedRectangle:
            size: self.size
            pos: self.pos
            radius: [20]

<CategoryCard>:
    size_hint: 1, 1 
    canvas.before:
        Color:
            rgb: 0.05, 0.05, 0.05
        Rectangle:
            size: self.size
            pos: self.pos
    AnchorLayout:
        anchor_x: 'center'
        anchor_y: 'center'
        size: root.size
        pos: root.pos
        Image:
            id: bg_image
            source: root.image_source
            keep_ratio: True
            allow_stretch: True
            size_hint: None, None
            width: (root.height * self.image_ratio if self.image_ratio > (root.width / root.height) else root.width) * root.zoom_scale
            height: (root.width / self.image_ratio if self.image_ratio <= (root.width / root.height) else root.height) * root.zoom_scale
    FloatLayout:
        size: root.size
        pos: root.pos
        Widget:
            size_hint: 1, 1
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            canvas:
                Color:
                    rgba: 0, 0, 0, 0.4
                Rectangle:
                    size: self.size
                    pos: self.pos
        Label:
            text: root.title_text
            font_size: '22sp'
            bold: True
            pos_hint: {'center_x': 0.5, 'center_y': 0.6}
            color: 1, 1, 1, 1
            outline_width: 2
            outline_color: 0, 0, 0, 1
        Label:
            id: desc_label
            text: root.desc_text
            font_size: '14sp'
            opacity: 0
            pos_hint: {'center_x': 0.5, 'center_y': 0.45}
            color: 0.9, 0.9, 0.9, 1

<FlippableCard>:
    orientation: 'vertical'
    size_hint: None, 1 
    width: 220 
    spacing: 5
    CardButton:
        id: card_image
        source: 'images/card_back.png' 
        allow_stretch: True
        keep_ratio: True
        size_hint: 1, 0.85
        on_release: root.flip()
    Label:
        id: card_label
        text: root.card_name
        size_hint: 1, 0.15
        font_size: '13sp'
        color: 1, 0.8, 0.4, 1
        opacity: 0
        text_size: self.size
        halign: 'center'
        valign: 'top'

<MoonWidget>:
    orientation: 'horizontal'
    size_hint: None, None
    size: 400, 100
    BoxLayout:
        orientation: 'vertical'
        size_hint: None, 1
        width: 100
        Image:
            id: moon_icon
            source: 'images/moon.png' 
            size_hint: 1, 0.7
            allow_stretch: True
            keep_ratio: True
        Label:
            text: root.date_text
            font_size: '11sp'
            color: 0.8, 0.8, 0.8, 1
            size_hint: 1, 0.3
            halign: 'center'
            valign: 'top'
    Label:
        id: tooltip
        text: root.advice_text
        color: root.advice_color
        font_size: '14sp'
        size_hint: 1, 1
        text_size: self.size
        valign: 'middle'
        halign: 'left'
        opacity: 0 
        padding_x: 10
""")