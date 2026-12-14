
import kivy

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.metrics import dp


Window.size = (400, 600)
Window.clearcolor = (0.12, 0.12, 0.18, 1)


class CalculatorApp(App):

    def build(self):

        self.expression = ""

        main = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        self.display = Label(
            text="0",
            font_size="42sp",
            color=(1, 1, 1, 1),
            halign="right",
            valign="middle",
            size_hint=(1, 0.25)
        )

        self.display.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )

        main.add_widget(self.display)

        buttons = [
            ["AC", "DEL", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["00", "0", ".", "="]
        ]

        grid = GridLayout(
            cols=4,
            spacing=dp(10),
            size_hint=(1, 0.75)
        )

        for row in buttons:

            for text in row:

                button = Button(
                    text=text,
                    font_size="24sp",
                    background_normal="",
                    background_color=self.get_color(text)
                )

                button.bind(
                    on_press=self.button_click
                )

                grid.add_widget(button)

        main.add_widget(grid)

        return main

    def get_color(self, text):

        if text in ["+", "-", "×", "÷"]:
            return (0.95, 0.45, 0.12, 1)

        if text == "=":
            return (0.15, 0.65, 0.45, 1)

        if text in ["AC", "DEL", "%"]:
            return (0.30, 0.32, 0.42, 1)

        return (0.20, 0.21, 0.29, 1)

    def button_click(self, instance):

        value = instance.text

        if value == "AC":
            self.expression = ""

        elif value == "DEL":
            self.expression = self.expression[:-1]

        elif value == "=":

            try:
                result = self.calculate(self.expression)
                self.expression = str(result)

            except Exception:
                self.expression = "Error"

        elif value == "%":

            try:
                result = self.calculate(self.expression) / 100
                self.expression = str(result)

            except Exception:
                pass

        else:

            if self.expression == "Error":
                self.expression = ""

            operators = ["+", "-", "×", "÷"]

            if value in operators:
                value = {
                    "×": "*",
                    "÷": "/"
                }.get(value, value)

            self.expression += value

        self.display.text = self.expression or "0"

    def calculate(self, expression):

        allowed = "0123456789.+-*/() "

        if not expression or any(
            char not in allowed for char in expression
        ):
            raise ValueError("Invalid expression")

        return eval(expression, {"__builtins__": {}}, {})


if __name__ == "__main__":
    CalculatorApp().run()
