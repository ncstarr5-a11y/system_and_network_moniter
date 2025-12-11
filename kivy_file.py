import kivy
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.button import Button
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.core.text import LabelBase

# Set window size and position
width = 400
height = 650
Window.size = (width, height)

# Center the window on the screen
screen_width = Window.system_size[0]
Window.left = 100
Window.top = 100

# Register custom fonts
LabelBase.register(name='TikTokRegular',
                   fn_regular='fonts/TikTok_Sans/static/TikTokSans_18pt-Regular.ttf')
LabelBase.register(name='TikTokBold',
                   fn_regular='fonts/TikTok_Sans/static/TikTokSans_18pt-Bold.ttf')
LabelBase.register(name='TikTokSemiBold',
                   fn_regular='fonts/TikTok_Sans/static/TikTokSans_18pt-SemiBold.ttf')

Builder.load_file('kivy.kv')
class MyMainWindow(BoxLayout):
    pass



class MyKivyApp(App):
    def build(self):
        return MyMainWindow() 




if __name__ == "__main__":
    MyKivyApp().run()