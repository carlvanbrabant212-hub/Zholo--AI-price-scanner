"""
ZHOLO — beginner-friendly Python Android app.
This first version shows a camera preview and lets you calculate a deal.
AI item recognition and live market-price lookup are not connected yet.
"""
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import NumericProperty, StringProperty
from kivy.clock import Clock

KV = """
<ZholoScreen>:
    orientation: "vertical"
    padding: "18dp"
    spacing: "12dp"
    canvas.before:
        Color:
            rgba: (0.04, 0.07, 0.12, 1)
        Rectangle:
            pos: self.pos
            size: self.size

    Label:
        text: "[b]ZHOLO[/b]"
        markup: True
        font_size: "30sp"
        color: (0.65, 0.9, 0.2, 1)
        size_hint_y: None
        height: "48dp"

    Label:
        text: "Point. Identify. Find the deal."
        color: (0.85, 0.88, 0.92, 1)
        size_hint_y: None
        height: "28dp"

    Camera:
        id: camera
        resolution: (640, 480)
        play: True

    Label:
        text: root.message
        color: (0.85, 0.88, 0.92, 1)
        size_hint_y: None
        height: "42dp"

    TextInput:
        id: asking
        hint_text: "Garage sale asking price (CAD)"
        input_filter: "float"
        multiline: False
        size_hint_y: None
        height: "48dp"
        font_size: "18sp"

    TextInput:
        id: value
        hint_text: "Estimated resale value (CAD)"
        input_filter: "float"
        multiline: False
        size_hint_y: None
        height: "48dp"
        font_size: "18sp"

    Button:
        text: "CALCULATE POTENTIAL PROFIT"
        size_hint_y: None
        height: "52dp"
        background_normal: ""
        background_color: (0.65, 0.9, 0.2, 1)
        color: (0.05, 0.08, 0.02, 1)
        on_release: root.calculate(asking.text, value.text)

    Label:
        text: root.result
        color: (0.65, 0.9, 0.2, 1)
        font_size: "20sp"
        size_hint_y: None
        height: "52dp"

    Label:
        text: "First build: camera preview + manual deal calculator. AI pricing comes next."
        color: (0.6, 0.65, 0.72, 1)
        font_size: "12sp"
        size_hint_y: None
        height: "38dp"
"""

class ZholoScreen(BoxLayout):
    message = StringProperty("Camera preview will appear above.")
    result = StringProperty("Enter both prices to compare.")

    def calculate(self, asking_text, value_text):
        # Convert what you typed into numbers.
        try:
            asking_price = float(asking_text)
            resale_value = float(value_text)
        except (TypeError, ValueError):
            self.result = "Enter both prices first."
            return

        # Potential profit is resale value minus the price you pay.
        profit = resale_value - asking_price

        if profit > 0:
            self.result = f"Potential difference: ${profit:.2f} CAD"
        elif profit < 0:
            self.result = f"${abs(profit):.2f} above estimated value"
        else:
            self.result = "Same as estimated value."

class ZholoApp(App):
    def build(self):
        Builder.load_string(KV)
        return ZholoScreen()

if __name__ == "__main__":
    ZholoApp().run()
