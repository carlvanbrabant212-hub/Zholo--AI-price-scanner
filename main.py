```python
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.camera import Camera
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.properties import StringProperty, BooleanProperty
from kivy.animation import Animation
from kivy.metrics import dp
from kivy.utils import platform

try:
    from android.permissions import Permission, request_permissions
    ANDROID_AVAILABLE = True
except ImportError:
    ANDROID_AVAILABLE = False


KV = """
<ZholoScreen>:
    BoxLayout:
        orientation: "vertical"
        spacing: dp(10)
        padding: dp(15)

        canvas.before:
            Color:
                rgba: 0.035, 0.055, 0.10, 1
            Rectangle:
                pos: self.pos
                size: self.size

        # HEADER
        BoxLayout:
            size_hint_y: None
            height: dp(55)
            spacing: dp(10)

            Button:
                text: "☰"
                font_size: "25sp"
                size_hint_x: None
                width: dp(55)
                background_color: 0.15, 0.20, 0.28, 1
                on_release: root.open_drawer()

            Label:
                text: "[b]ZHOLO[/b]"
                markup: True
                font_size: "27sp"
                color: 0.65, 1, 0.15, 1
                halign: "left"

            Label:
                text: "V1 BETA"
                font_size: "11sp"
                size_hint_x: None
                width: dp(65)
                color: 0.65, 1, 0.15, 1

        # MAIN CONTENT
        ScrollView:
            do_scroll_x: False

            BoxLayout:
                orientation: "vertical"
                spacing: dp(12)
                size_hint_y: None
                height: self.minimum_height
                padding: dp(2)

                Label:
                    text: "[b]Scan an item[/b]"
                    markup: True
                    font_size: "23sp"
                    size_hint_y: None
                    height: dp(40)
                    color: 1, 1, 1, 1

                Label:
                    text: "Find out what your garage sale items are worth."
                    font_size: "13sp"
                    size_hint_y: None
                    height: dp(30)
                    color: 0.7, 0.75, 0.82, 1

                # CAMERA CARD
                BoxLayout:
                    orientation: "vertical"
                    size_hint_y: None
                    height: dp(270)
                    padding: dp(10)
                    spacing: dp(8)

                    canvas.before:
                        Color:
                            rgba: 0.09, 0.12, 0.18, 1
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [dp(15)]

                    Label:
                        text: "[b]CAMERA SCANNER[/b]"
                        markup: True
                        size_hint_y: None
                        height: dp(25)
                        color: 0.65, 1, 0.15, 1

                    Camera:
                        id: camera
                        resolution: (640, 480)
                        play: False

                    Button:
                        text: "START CAMERA"
                        size_hint_y: None
                        height: dp(42)
                        background_color: 0.65, 1, 0.15, 1
                        color: 0.03, 0.05, 0.08, 1
                        on_release: root.enable_camera()

                Label:
                    text: root.message
                    size_hint_y: None
                    height: dp(45)
                    color: 0.8, 0.85, 0.9, 1
                    font_size: "13sp"

                # PRICE CALCULATOR
                BoxLayout:
                    orientation: "vertical"
                    size_hint_y: None
                    height: dp(245)
                    padding: dp(12)
                    spacing: dp(9)

                    canvas.before:
                        Color:
                            rgba: 0.09, 0.12, 0.18, 1
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [dp(15)]

                    Label:
                        text: "[b]DEAL CALCULATOR[/b]"
                        markup: True
                        size_hint_y: None
                        height: dp(30)
                        color: 0.65, 1, 0.15, 1

                    TextInput:
                        id: asking_price
                        hint_text: "Seller's asking price ($)"
                        multiline: False
                        input_filter: "float"
                        size_hint_y: None
                        height: dp(42)
                        background_color: 0.15, 0.18, 0.25, 1
                        foreground_color: 1, 1, 1, 1
                        hint_text_color: 0.6, 0.65, 0.7, 1

                    TextInput:
                        id: resale_price
                        hint_text: "Estimated resale price ($)"
                        multiline: False
                        input_filter: "float"
                        size_hint_y: None
                        height: dp(42)
                        background_color: 0.15, 0.18, 0.25, 1
                        foreground_color: 1, 1, 1, 1
                        hint_text_color: 0.6, 0.65, 0.7, 1

                    Button:
                        text: "CALCULATE PROFIT"
                        size_hint_y: None
                        height: dp(42)
                        background_color: 0.65, 1, 0.15, 1
                        color: 0.03, 0.05, 0.08, 1
                        on_release: root.calculate()

                Label:
                    text: root.result
                    size_hint_y: None
                    height: dp(65)
                    color: 0.65, 1, 0.15, 1
                    font_size: "16sp"
                    halign: "center"
                    valign: "middle"
                    text_size: self.width, None

                Widget:
                    size_hint_y: None
                    height: dp(15)

    # DRAWER BACKGROUND
    Button:
        id: scrim
        size_hint: (1, 1)
        opacity: 1 if root.drawer_open else 0
        disabled: not root.drawer_open
        background_color: 0, 0, 0, 0.65 if root.drawer_open else 0
        on_release: root.close_drawer()

    # SIDE MENU
    BoxLayout:
        id: drawer
        orientation: "vertical"
        size_hint: (None, 1)
        width: dp(260)
        x: 0 if root.drawer_open else -self.width
        padding: dp(15)
        spacing: dp(12)

        canvas.before:
            Color:
                rgba: 0.07, 0.09, 0.14, 1
            Rectangle:
                pos: self.pos
                size: self.size

        Label:
            text: "[b]ZHOLO MENU[/b]"
            markup: True
            font_size: "23sp"
            color: 0.65, 1, 0.15, 1
            size_hint_y: None
            height: dp(65)

        Button:
            text: "Home"
            size_hint_y: None
            height: dp(48)
            on_release: root.go_home()

        Button:
            text: "How to Use"
            size_hint_y: None
            height: dp(48)
            on_release: root.show_help()

        Button:
            text: "Camera Permissions"
            size_hint_y: None
            height: dp(48)
            on_release: root.request_camera()

        Button:
            text: "About Zholo"
            size_hint_y: None
            height: dp(48)
            on_release: root.show_about()

        Widget:

        Button:
            text: "Close Menu"
            size_hint_y: None
            height: dp(48)
            background_color: 0.65, 1, 0.15, 1
            color: 0.03, 0.05, 0.08, 1
            on_release: root.close_drawer()


"""


class ZholoScreen(FloatLayout):
    message = StringProperty(
        "Camera ready when you are."
    )

    result = StringProperty(
        "Enter prices above to calculate your potential profit."
    )

    drawer_open = BooleanProperty(False)

    def open_drawer(self):
        self.drawer_open = True
        drawer = self.ids.drawer
        Animation.cancel_all(drawer)
        Animation(x=0, duration=0.2).start(drawer)

    def close_drawer(self):
        self.drawer_open = False
        drawer = self.ids.drawer
        Animation.cancel_all(drawer)
        Animation(x=-drawer.width, duration=0.2).start(drawer)

    def go_home(self):
        self.close_drawer()
        self.message = "Welcome to Zholo! Ready to scan an item?"

    def show_help(self):
        self.close_drawer()
        self.message = (
            "Point your camera at an item. "
            "Use the deal calculator to estimate profit."
        )

    def show_about(self):
        self.close_drawer()
        self.message = (
            "Zholo v1 (beta) - Your garage sale price assistant."
        )

    def request_camera(self):
        self.close_drawer()

        if platform == "android" and ANDROID_AVAILABLE:
            request_permissions(
                [Permission.CAMERA],
                self.permission_callback
            )
        else:
            self.message = (
                "Camera permissions are managed by your device."
            )

    def permission_callback(self, permissions, grants):
        if grants and all(grants):
            self.enable_camera()
        else:
            self.message = (
                "Camera permission denied. Enable it in Android Settings."
            )

    def enable_camera(self):
        try:
            self.ids.camera.play = True
            self.message = "Camera started. Point it at an item."
        except Exception as error:
            self.message = "Could not start camera: " + str(error)

    def calculate(self):
        asking = self.ids.asking_price.text.strip()
        resale = self.ids.resale_price.text.strip()

        if not asking or not resale:
            self.result = "Please enter both prices."
            return

        try:
            asking = float(asking)
            resale = float(resale)

            if asking < 0 or resale < 0:
                self.result = "Prices cannot be negative."
                return

            profit = resale - asking

            if profit > 0:
                self.result = (
                    "Potential profit: $%.2f\n"
                    "This could be a good deal!"
                ) % profit

            elif profit < 0:
                self.result = (
                    "Potential loss: $%.2f\n"
                    "You would lose money."
                ) % abs(profit)

            else:
                self.result = "You would break even."

        except ValueError:
            self.result = "Please enter valid numbers."


class ZholoApp(App):

    def build(self):
        Builder.load_string(KV)
        return ZholoScreen()

    def on_start(self):
        if platform == "android" and ANDROID_AVAILABLE:
            request_permissions(
                [Permission.CAMERA],
                self.permission_callback
            )

    def permission_callback(self, permissions, grants):
        if grants and all(grants):
            self.root.enable_camera()
        else:
            self.root.message = (
                "Camera permission denied. Enable it in Android Settings."
            )


if __name__ == "__main__":
    ZholoApp().run()
```
