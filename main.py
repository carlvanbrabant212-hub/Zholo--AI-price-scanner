
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.floatlayout import FloatLayout
from kivy.properties import StringProperty, BooleanProperty
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.utils import platform


KV = """
<ZholoScreen>:
    orientation: "vertical"

    canvas.before:
        Color:
            rgba: (0.035, 0.055, 0.09, 1)
        Rectangle:
            pos: self.pos
            size: self.size

    # Main app screen
    BoxLayout:
        orientation: "vertical"
        padding: dp(16)
        spacing: dp(12)

        # Top navigation
        BoxLayout:
            size_hint_y: None
            height: dp(58)
            spacing: dp(12)

            Button:
                text: "☰"
                font_size: "27sp"
                size_hint_x: None
                width: dp(52)
                background_normal: ""
                background_color: (0.12, 0.17, 0.23, 1)
                on_release: root.toggle_drawer()

            Label:
                text: "[b]ZHOLO[/b]"
                markup: True
                font_size: "28sp"
                color: (0.68, 0.92, 0.25, 1)
                halign: "left"

            Label:
                text: "V1 BETA"
                font_size: "11sp"
                color: (0.68, 0.92, 0.25, 1)
                size_hint_x: None
                width: dp(55)

        ScrollView:
            do_scroll_x: False
            bar_width: dp(3)

            BoxLayout:
                orientation: "vertical"
                spacing: dp(13)
                size_hint_y: None
                height: self.minimum_height

                Label:
                    text: "Point. Identify. Find the deal."
                    color: (0.78, 0.83, 0.90, 1)
                    font_size: "14sp"
                    size_hint_y: None
                    height: dp(32)

                # Camera card
                BoxLayout:
                    orientation: "vertical"
                    padding: dp(10)
                    spacing: dp(8)
                    size_hint_y: None
                    height: dp(275)

                    canvas.before:
                        Color:
                            rgba: (0.10, 0.14, 0.20, 1)
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [dp(20)]

                    Label:
                        text: "[b]ITEM SCANNER[/b]"
                        markup: True
                        color: (0.68, 0.92, 0.25, 1)
                        size_hint_y: None
                        height: dp(28)

                    Camera:
                        id: camera
                        resolution: (640, 480)
                        play: False

                    Label:
                        text: root.message
                        color: (0.85, 0.88, 0.92, 1)
                        font_size: "12sp"
                        size_hint_y: None
                        height: dp(42)
                        text_size: self.width, None
                        halign: "center"
                        valign: "middle"

                # Instructions
                BoxLayout:
                    orientation: "vertical"
                    padding: dp(14)
                    spacing: dp(6)
                    size_hint_y: None
                    height: dp(112)

                    canvas.before:
                        Color:
                            rgba: (0.09, 0.13, 0.18, 1)
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [dp(18)]

                    Label:
                        text: "[b]HOW TO GET STARTED[/b]"
                        markup: True
                        color: (0.68, 0.92, 0.25, 1)
                        size_hint_y: None
                        height: dp(25)
                        halign: "left"

                    Label:
                        text: "1. Allow camera access when Android asks.\\n2. Point your camera at an item.\\n3. Enter prices below to calculate a deal."
                        color: (0.83, 0.87, 0.92, 1)
                        font_size: "12sp"
                        halign: "left"
                        valign: "middle"
                        text_size: self.width, self.height

                Label:
                    text: "[b]DEAL CALCULATOR[/b]"
                    markup: True
                    color: (0.68, 0.92, 0.25, 1)
                    font_size: "17sp"
                    size_hint_y: None
                    height: dp(35)

                TextInput:
                    id: asking
                    hint_text: "Asking price (CAD)"
                    input_filter: "float"
                    multiline: False
                    size_hint_y: None
                    height: dp(52)
                    font_size: "16sp"
                    padding: [dp(15), dp(15)]
                    background_normal: ""
                    background_active: ""
                    background_color: (0.12, 0.17, 0.23, 1)
                    foreground_color: (1, 1, 1, 1)
                    hint_text_color: (0.62, 0.68, 0.76, 1)
                    cursor_color: (0.68, 0.92, 0.25, 1)

                TextInput:
                    id: value
                    hint_text: "Estimated resale value (CAD)"
                    input_filter: "float"
                    multiline: False
                    size_hint_y: None
                    height: dp(52)
                    font_size: "16sp"
                    padding: [dp(15), dp(15)]
                    background_normal: ""
                    background_active: ""
                    background_color: (0.12, 0.17, 0.23, 1)
                    foreground_color: (1, 1, 1, 1)
                    hint_text_color: (0.62, 0.68, 0.76, 1)
                    cursor_color: (0.68, 0.92, 0.25, 1)

                Button:
                    text: "CALCULATE MY PROFIT"
                    size_hint_y: None
                    height: dp(54)
                    font_size: "15sp"
                    bold: True
                    background_normal: ""
                    background_color: (0.68, 0.92, 0.25, 1)
                    color: (0.04, 0.07, 0.03, 1)
                    on_release: root.calculate(asking.text, value.text)

                Label:
                    text: root.result
                    color: (0.68, 0.92, 0.25, 1)
                    font_size: "19sp"
                    size_hint_y: None
                    height: dp(55)
                    text_size: self.width, None
                    halign: "center"
                    valign: "middle"

                Label:
                    text: "Zholo v1 (beta)  •  Made for finding deals"
                    color: (0.50, 0.57, 0.66, 1)
                    font_size: "11sp"
                    size_hint_y: None
                    height: dp(30)

    # Dark overlay behind the side menu
    Button:
        id: scrim
        opacity: 0
        disabled: True
        background_normal: ""
        background_color: (0, 0, 0, 0.65)
        on_release: root.close_drawer()

    # Sliding side menu
    BoxLayout:
        id: drawer
        orientation: "vertical"
        size_hint: (None, 1)
        width: dp(280)
        x: -self.width
        padding: dp(20)
        spacing: dp(13)

        canvas.before:
            Color:
                rgba: (0.07, 0.10, 0.15, 1)
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [0, dp(22), dp(22), 0]

        Label:
            text: "[b]ZHOLO[/b]"
            markup: True
            font_size: "27sp"
            color: (0.68, 0.92, 0.25, 1)
            size_hint_y: None
            height: dp(65)

        Label:
            text: "YOUR GARAGE SALE ASSISTANT"
            font_size: "10sp"
            color: (0.65, 0.71, 0.79, 1)
            size_hint_y: None
            height: dp(25)

        Widget:
            size_hint_y: None
            height: dp(8)

        Button:
            text: "⌂   Home"
            size_hint_y: None
            height: dp(50)
            background_normal: ""
            background_color: (0.14, 0.19, 0.25, 1)
            on_release: root.go_home()

        Button:
            text: "?   How to Use"
            size_hint_y: None
            height: dp(50)
            background_normal: ""
            background_color: (0.14, 0.19, 0.25, 1)
            on_release: root.show_help()

        Button:
            text: "▣   Camera Permissions"
            size_hint_y: None
            height: dp(50)
            background_normal: ""
            background_color: (0.14, 0.19, 0.25, 1)
            on_release: root.ask_camera_permission()

        Button:
            text: "i   About Zholo"
            size_hint_y: None
            height: dp(50)
            background_normal: ""
            background_color: (0.14, 0.19, 0.25, 1)
            on_release: root.show_about()

        Widget:

        Button:
            text: "CLOSE MENU"
            size_hint_y: None
            height: dp(48)
            background_normal: ""
            background_color: (0.68, 0.92, 0.25, 1)
            color: (0.04, 0.07, 0.03, 1)
            on_release: root.close_drawer()


class ZholoScreen(FloatLayout):
    message = StringProperty("Camera is waiting for permission.")
    result = StringProperty("Enter both prices to compare.")
    drawer_open = BooleanProperty(False)

    def toggle_drawer(self):
        if self.drawer_open:
            self.close_drawer()
        else:
            self.open_drawer()

    def open_drawer(self):
        self.drawer_open = True
        drawer = self.ids.drawer
        self.ids.scrim.disabled = False
        self.ids.scrim.opacity = 1
        Animation.cancel_all(drawer, "x")
        Animation(x=0, duration=0.22).start(drawer)

    def close_drawer(self):
        self.drawer_open = False
        drawer = self.ids.drawer
        self.ids.scrim.opacity = 0
        self.ids.scrim.disabled = True
        Animation.cancel_all(drawer, "x")
        Animation(x=-drawer.width, duration=0.22).start(drawer)

    def go_home(self):
        self.close_drawer()
        self.message = "Camera is ready when permission is granted."

    def show_help(self):
        self.close_drawer()
        self.message = "Allow camera access, point at an item, then enter its asking and resale prices."

    def show_about(self):
        self.close_drawer()
        self.message = "Zholo v1 (beta) - AI recognition and live market pricing are coming later."

    def ask_camera_permission(self):
        self.close_drawer()
        app = App.get_running_app()
        app.request_camera()

    def calculate(self, asking_text, value_text):
        try:
            asking_price = float(asking_text)
            resale_value = float(value_text)
        except (TypeError, ValueError):
            self.result = "Please enter both prices."
            return

        if asking_price < 0 or resale_value < 0:
            self.result = "Prices cannot be negative."
            return

        profit = resale_value - asking_price

        if profit > 0:
            self.result = f"Potential profit: ${profit:.2f} CAD"
        elif profit < 0:
            self.result = f"${abs(profit):.2f} above estimated value"
        else:
            self.result = "Same as estimated value."


class ZholoApp(App):

    def build(self):
        return Builder.load_string(KV)

    def on_start(self):
        Clock.schedule_once(lambda dt: self.request_camera(), 0.8)

    def request_camera(self):
        if platform != "android":
            self.enable_camera()
            return

        try:
            from android.permissions import (
                Permission,
                request_permissions,
                check_permission
            )

            if check_permission(Permission.CAMERA):
                self.enable_camera()
            else:
                self.root.message = "Please allow camera access in the popup."
                request_permissions(
                    [Permission.CAMERA],
                    self.permission_callback
                )

        except Exception as error:
            self.root.message = "Camera permission could not be requested."
            print("Camera permission error:", error)

    def permission_callback(self, permissions, grants):
        if grants and all(grants):
            Clock.schedule_once(lambda dt: self.enable_camera(), 0.3)
        else:
            self.root.message = (
                "Camera access denied. Open the side menu and "
                "choose Camera Permissions, or enable it in Android Settings."
            )

    def enable_camera(self):
        try:
            self.root.ids.camera.play = True
            self.root.message = "Camera ready! Point at an item."
        except Exception as error:
            self.root.message = "Camera could not start. Check camera access."
            print("Camera start error:", error)


if __name__ == "__main__":
    ZholoApp().run()
