import sys
import random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QFrame
)
from PyQt5.QtCore import Qt, QPropertyAnimation
from PyQt5.QtGui import QFont

from PyQt5.QtWidgets import QGraphicsDropShadowEffect
from PyQt5.QtGui import QColor



class RockPaperScissors(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rock Paper Scissors")

        self.player_score = 0
        self.computer_score = 0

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
        main_layout.setSpacing(25)

        title = QLabel("Rock • Paper • Scissors")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title.setStyleSheet("color: white;")
        main_layout.addWidget(title)

        self.result_label = QLabel("Make your move")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setFont(QFont("Segoe UI", 14))
        self.result_label.setStyleSheet("color: #f1f1f1;")
        main_layout.addWidget(self.result_label)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)

        self.rock_btn = self.create_button("🪨 Rock")
        self.paper_btn = self.create_button("📄 Paper")
        self.scissors_btn = self.create_button("✂️ Scissors")

        self.rock_btn.clicked.connect(lambda: self.play("Rock"))
        self.paper_btn.clicked.connect(lambda: self.play("Paper"))
        self.scissors_btn.clicked.connect(lambda: self.play("Scissors"))

        button_layout.addWidget(self.rock_btn)
        button_layout.addWidget(self.paper_btn)
        button_layout.addWidget(self.scissors_btn)

        main_layout.addLayout(button_layout)

        score_frame = QFrame()
        score_frame.setStyleSheet("""
            QFrame {
                background: rgba(255, 255, 255, 0.15);
                border-radius: 15px;
            }
        """)
        score_layout = QHBoxLayout()

        self.player_score_label = QLabel("Player: 0")
        self.computer_score_label = QLabel("Computer: 0")

        for lbl in (self.player_score_label, self.computer_score_label):
            lbl.setFont(QFont("Segoe UI", 12, QFont.Bold))
            lbl.setStyleSheet("color: white;")

        score_layout.addWidget(self.player_score_label)
        score_layout.addWidget(self.computer_score_label)
        score_frame.setLayout(score_layout)

        main_layout.addWidget(score_frame)

        self.setLayout(main_layout)

    def create_button(self, text):
        btn = QPushButton(text)
        btn.setFixedSize(130, 60)
        btn.setFont(QFont("Segoe UI", 11, QFont.Bold))
        btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffffff,
                    stop:1 #d9d9d9
                );
                border-radius: 15px;
                border: none;
                color: #333;
                
            }
            QPushButton:hover {
                background: #f5f5f5;
            }
            QPushButton:pressed {
                background: #cfcfcf;
                padding-top: 4px;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(6)
        shadow.setColor(QColor(0, 0, 0, 150))
        btn.setGraphicsEffect(shadow)

        return btn

    def play(self, player_choice):
        computer_choice = random.choice(["Rock", "Paper", "Scissors"])

        if player_choice == computer_choice:
            result = "It's a Draw!"
        elif (
            (player_choice == "Rock" and computer_choice == "Scissors") or
            (player_choice == "Paper" and computer_choice == "Rock") or
            (player_choice == "Scissors" and computer_choice == "Paper")
        ):
            self.player_score += 1
            result = "You Win!"
        else:
            self.computer_score += 1
            result = "Computer Wins!"

        self.player_score_label.setText(f"Player: {self.player_score}")
        self.computer_score_label.setText(f"Computer: {self.computer_score}")

        self.result_label.setText(
            f"You: {player_choice} | Computer: {computer_choice}\n{result}"
        )

        self.animate_result()

    def animate_result(self):
        animation = QPropertyAnimation(self.result_label, b"windowOpacity")
        animation.setDuration(400)
        animation.setStartValue(0.3)
        animation.setEndValue(1)
        animation.start()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RockPaperScissors()
    window.show()
    sys.exit(app.exec_())
