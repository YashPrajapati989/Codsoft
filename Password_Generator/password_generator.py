import sys
import random
import string
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QLineEdit, QCheckBox, QFrame
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIntValidator

from PyQt5.QtWidgets import QGraphicsDropShadowEffect
from PyQt5.QtGui import QColor

class PasswordGenerator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Password Generator")
        self.init_ui()

    def init_ui(self):
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(
                    spread:pad,
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1e3c72,
                    stop:1 #2a5298
                );
            }
        """)

        main_layout = QVBoxLayout()
        main_layout.setSpacing(20)

        # Add stretch to center content vertically
        main_layout.addStretch()

        # Create a container widget for the main features
        container = QWidget()
        container_layout = QVBoxLayout()
        container_layout.setSpacing(20)
        container_layout.setAlignment(Qt.AlignCenter)

        title = QLabel("🔐 Password Generator")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title.setStyleSheet("color: white;")
        container_layout.addWidget(title)

        length_layout = QHBoxLayout()
        length_layout.setAlignment(Qt.AlignCenter)
        length_label = QLabel("Password Length:")
        length_label.setFont(QFont("Segoe UI", 12))
        length_label.setStyleSheet("color: white;")
        self.length_input = QLineEdit()
        self.length_input.setValidator(QIntValidator(1, 100))
        self.length_input.setText("12")
        self.length_input.setStyleSheet("""
            QLineEdit {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 5px;
                padding: 5px;
                font-size: 12px;
            }
        """)
        length_layout.addWidget(length_label)
        length_layout.addWidget(self.length_input)
        container_layout.addLayout(length_layout)

        options_layout = QVBoxLayout()
        options_layout.setAlignment(Qt.AlignCenter)
        self.include_letters = QCheckBox("Include Letters")
        self.include_digits = QCheckBox("Include Digits")
        self.include_punctuation = QCheckBox("Include Special Characters")
        for cb in (self.include_letters, self.include_digits, self.include_punctuation):
            cb.setChecked(True)
            cb.setStyleSheet("color: white; font-size: 12px;")
            options_layout.addWidget(cb)
        container_layout.addLayout(options_layout)

        self.generate_btn = QPushButton("Generate Password")
        self.generate_btn.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.generate_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffffff,
                    stop:1 #d9d9d9
                );
                border-radius: 10px;
                border: none;
                color: #333;
                padding: 10px;
            }
            QPushButton:hover {
                background: #f5f5f5;
            }
            QPushButton:pressed {
                background: #cfcfcf;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(6)
        shadow.setColor(QColor(0, 0, 0, 150))
        self.generate_btn.setGraphicsEffect(shadow)
        self.generate_btn.clicked.connect(self.generate_password)
        container_layout.addWidget(self.generate_btn, alignment=Qt.AlignCenter)

        self.password_label = QLabel("Generated Password: ")
        self.password_label.setAlignment(Qt.AlignCenter)
        self.password_label.setFont(QFont("Segoe UI", 14))
        self.password_label.setStyleSheet("color: #f1f1f1; background: rgba(255, 255, 255, 0.1); border-radius: 10px; padding: 10px;")
        container_layout.addWidget(self.password_label, alignment=Qt.AlignCenter)

        container.setLayout(container_layout)
        main_layout.addWidget(container)

        # Add stretch to center content vertically
        main_layout.addStretch()

        self.setLayout(main_layout)

    def generate_password(self):
        try:
            length = int(self.length_input.text())
            characters = ""
            if self.include_letters.isChecked():
                characters += string.ascii_letters
            if self.include_digits.isChecked():
                characters += string.digits
            if self.include_punctuation.isChecked():
                characters += string.punctuation
            if not characters:
                self.password_label.setText("Please select at least one character type.")
                return
            password = "".join(random.choice(characters) for _ in range(length))
            self.password_label.setText(f"Generated Password: {password}")
        except ValueError:
            self.password_label.setText("Invalid length. Please enter a number.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PasswordGenerator()
    window.show()
    sys.exit(app.exec_())
