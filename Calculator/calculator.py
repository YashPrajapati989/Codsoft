import sys
import math
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QPushButton, QLineEdit, QListWidget, QHBoxLayout
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pro Calculator")
        self.setFixedSize(520, 520)
        self.history_visible = False
        self.init_ui()

    def init_ui(self):
        main_layout = QHBoxLayout(self)

        # LEFT SIDE
        left_layout = QVBoxLayout()

        self.display = QLineEdit()
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFixedHeight(70)
        self.display.setStyleSheet("""
            QLineEdit {
                background: #1e1e1e;
                color: white;
                font-size: 28px;
                padding: 10px;
                border-radius: 8px;
            }
        """)
        left_layout.addWidget(self.display)

        # 🔽 TOGGLE BUTTON
        self.toggle_btn = QPushButton("Show History")
        self.toggle_btn.setFixedHeight(35)
        self.toggle_btn.clicked.connect(self.toggle_history)
        self.toggle_btn.setStyleSheet("""
            QPushButton {
                background-color: #3a3a3a;
                color: white;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #555;
            }
        """)
        left_layout.addWidget(self.toggle_btn)

        # BUTTON GRID
        grid = QGridLayout()
        grid.setSpacing(8)

        buttons = [
            ('sin', 0, 0), ('cos', 0, 1), ('tan', 0, 2), ('√', 0, 3),
            ('C', 1, 0), ('⌫', 1, 1), ('%', 1, 2), ('/', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2, 1, 2)
        ]

        for btn in buttons:
            text, row, col = btn[:3]
            rowspan = btn[3] if len(btn) == 5 else 1
            colspan = btn[4] if len(btn) == 5 else 1

            b = QPushButton(text)
            b.setFixedHeight(55)
            b.clicked.connect(lambda _, t=text: self.on_click(t))
            b.setStyleSheet(self.button_style(text))
            grid.addWidget(b, row, col, rowspan, colspan)

        left_layout.addLayout(grid)
        main_layout.addLayout(left_layout, 3)

        # 👉 HISTORY PANEL (hidden initially)
        self.history = QListWidget()
        self.history.setFixedWidth(180)
        self.history.setVisible(False)
        self.history.setStyleSheet("""
            QListWidget {
                background: #121212;
                color: white;
                font-size: 14px;
                border-radius: 8px;
            }
        """)
        main_layout.addWidget(self.history, 1)

        self.setStyleSheet("background-color: #0f0f0f;")

    def toggle_history(self):
        self.history_visible = not self.history_visible
        self.history.setVisible(self.history_visible)
        self.toggle_btn.setText(
            "Hide History" if self.history_visible else "Show History"
        )

    def button_style(self, text):
        if text in {'+', '-', '*', '/', '=', '%'}:
            color = "#ff9500"
        elif text in {'C', '⌫'}:
            color = "#ff3b30"
        elif text in {'sin', 'cos', 'tan', '√'}:
            color = "#5856d6"
        else:
            color = "#2c2c2c"

        return f"""
            QPushButton {{
                background-color: {color};
                color: white;
                font-size: 18px;
                border-radius: 8px;
            }}
            QPushButton:hover {{
                background-color: #444;
            }}
        """

    def on_click(self, text):
        try:
            if text == 'C':
                self.display.clear()
            elif text == '⌫':
                self.display.setText(self.display.text()[:-1])
            elif text == '=':
                expr = self.display.text()
                result = eval(expr, {"__builtins__": None}, math.__dict__)
                self.history.addItem(f"{expr} = {result}")
                self.display.setText(str(result))
            elif text == '√':
                self.display.setText(str(math.sqrt(float(self.display.text()))))
            elif text in {'sin', 'cos', 'tan'}:
                value = float(self.display.text())
                self.display.setText(str(getattr(math, text)(math.radians(value))))
            else:
                self.display.setText(self.display.text() + text)
        except:
            self.display.setText("Error")

    def keyPressEvent(self, event):
        if event.text().isdigit() or event.text() in "+-*/.%":
            self.display.setText(self.display.text() + event.text())
        elif event.key() == Qt.Key_Backspace:
            self.display.setText(self.display.text()[:-1])
        elif event.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.on_click('=')


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = Calculator()
    app.setWindowIcon(QIcon("icon.ico"))
    calc.show()
    sys.exit(app.exec())
