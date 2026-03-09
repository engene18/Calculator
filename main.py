import sys
from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QLineEdit
from PyQt6.QtCore import Qt


# -----------------------------
# MODEL
# -----------------------------
class Calculator:

    def __init__(self):
        self.expression = ""

    def add_to_expression(self, char: str):
        self.expression += char

    def remove_last_character(self):
        self.expression = self.expression[:-1]

    def clear_expression(self):
        self.expression = ""

    def calculate(self):
        try:
            result = eval(self.expression)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.expression = str(result)
            return result

        except ZeroDivisionError:
            self.expression = ""
            return "Error: Division by zero"

        except:
            self.expression = ""
            return "Error"

    def get_expression(self):
        return self.expression


# -----------------------------
# CONTROLLER + VIEW
# -----------------------------
class CalculatorWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.calculator = Calculator()

        self.setWindowTitle("MVC Calculator")
        self.setFixedSize(300, 400)

        self.create_ui()

    def create_ui(self):

        layout = QGridLayout()

        self.input = QLineEdit()
        self.input.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.input.setReadOnly(True)
        self.input.setFixedHeight(40)

        layout.addWidget(self.input, 0, 0, 1, 4)

        buttons = [
            ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
            ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
            ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
            ("0",4,0), ("C",4,1), ("=",4,2), ("+",4,3)
        ]

        for text,row,col in buttons:
            button = QPushButton(text)
            button.clicked.connect(lambda checked, t=text: self.on_button_click(t))
            layout.addWidget(button,row,col)

        self.setLayout(layout)

    def on_button_click(self, char):

        if char == "C":
            self.calculator.clear_expression()
            self.update_display()

        elif char == "=":
            result = self.calculator.calculate()
            self.input.setText(str(result))

        else:
            self.calculator.add_to_expression(char)
            self.update_display()

    def update_display(self):
        self.input.setText(self.calculator.get_expression())


# -----------------------------
# MAIN PROGRAM
# -----------------------------
app = QApplication(sys.argv)

window = CalculatorWindow()
window.show()

sys.exit(app.exec())